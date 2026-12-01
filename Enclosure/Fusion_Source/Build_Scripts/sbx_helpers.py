
"""Shared helpers for the SPARKBOX LABS REL3 enclosure Fusion scripts."""
import adsk.core
import adsk.fusion

P = adsk.core.Point3D.create
VI = adsk.core.ValueInput
H_DIM = adsk.fusion.DimensionOrientations.HorizontalDimensionOrientation
V_DIM = adsk.fusion.DimensionOrientations.VerticalDimensionOrientation
NEW_BODY = adsk.fusion.FeatureOperations.NewBodyFeatureOperation
JOIN = adsk.fusion.FeatureOperations.JoinFeatureOperation
CUT = adsk.fusion.FeatureOperations.CutFeatureOperation


class Ctx:
    def __init__(self):
        self.app = adsk.core.Application.get()
        self.design = adsk.fusion.Design.cast(self.app.activeProduct)
        self.root = self.design.rootComponent
        self.units = self.design.unitsManager

    def ev(self, expression):
        """Evaluate a length expression to internal centimetres."""
        return self.units.evaluateExpression(expression, "mm")

    def mm(self, expression):
        return self.ev(expression) * 10.0

    def param(self, name, expression, comment=""):
        existing = self.design.userParameters.itemByName(name)
        if existing:
            existing.expression = expression
            return existing
        return self.design.userParameters.add(name, VI.createByString(expression), "mm", comment)

    def component(self, name, parent=None):
        parent = parent or self.root
        for occurrence in parent.occurrences:
            if occurrence.component.name == name:
                return occurrence.component
        occurrence = parent.occurrences.addNewComponent(adsk.core.Matrix3D.create())
        occurrence.component.name = name
        return occurrence.component

    def body(self, component, name):
        for body in component.bRepBodies:
            if body.name == name:
                return body
        return None


def new_sketch(component, name, plane=None):
    sketch = component.sketches.add(plane or component.xYConstructionPlane)
    sketch.name = name
    return sketch


def _dim_or_align(ctx, sketch, point, orientation, expression, text_point):
    """Dimension from the sketch origin, or align to an earlier point that already carries the same value.

    Fusion rejects a second origin dimension with an identical value as over-constrained, so equal
    coordinates are tied with a horizontal/vertical point constraint to the first dimensioned point.
    """
    registry = ctx.__dict__.setdefault("registry", {})
    value = ctx.ev(expression)
    key = (sketch.name, orientation, round(value, 6))
    if key in registry:
        other, other_expression = registry[key]
        if other_expression != expression:
            print("NOTE: %s aligned to equal-valued %s in %s" % (expression, other_expression, sketch.name))
        if orientation == H_DIM:
            sketch.geometricConstraints.addVerticalPoints(other, point)
        else:
            sketch.geometricConstraints.addHorizontalPoints(other, point)
        return
    dim = sketch.sketchDimensions.addDistanceDimension(sketch.originPoint, point, orientation, text_point)
    dim.parameter.expression = expression
    registry[key] = (point, expression)


def _locate(ctx, sketch, point, x_expr, y_expr):
    """Dimension a sketch point from the sketch origin with parameter expressions."""
    origin = sketch.originPoint
    x_value = ctx.ev(x_expr)
    y_value = ctx.ev(y_expr)
    if abs(x_value) > 1e-7:
        _dim_or_align(ctx, sketch, point, H_DIM, x_expr, P(x_value / 2, y_value + 0.4, 0))
    else:
        sketch.geometricConstraints.addVerticalPoints(origin, point)
    if abs(y_value) > 1e-7:
        _dim_or_align(ctx, sketch, point, V_DIM, y_expr, P(x_value + 0.4, y_value / 2, 0))
    else:
        sketch.geometricConstraints.addHorizontalPoints(origin, point)


def rect(ctx, sketch, x_expr, y_expr, w_expr, h_expr):
    """Rectangle from lower-left corner (x, y) with size (w, h); every value is a parameter expression."""
    x0, y0, w, h = ctx.ev(x_expr), ctx.ev(y_expr), ctx.ev(w_expr), ctx.ev(h_expr)
    lines = sketch.sketchCurves.sketchLines.addTwoPointRectangle(P(x0, y0, 0), P(x0 + w, y0 + h, 0))
    constraints = sketch.geometricConstraints
    points = []
    for index in range(4):
        line = lines.item(index)
        if line.geometricConstraints.count < 3:
            start, end = line.startSketchPoint.geometry, line.endSketchPoint.geometry
            if abs(start.y - end.y) < 1e-9:
                constraints.addHorizontal(line)
            else:
                constraints.addVertical(line)
        points.append(line.startSketchPoint)
    low = min(points, key=lambda p: p.geometry.x + p.geometry.y)
    high = max(points, key=lambda p: p.geometry.x + p.geometry.y)
    _locate(ctx, sketch, low, x_expr, y_expr)
    dims = sketch.sketchDimensions
    dims.addDistanceDimension(low, high, H_DIM, P(x0 + w / 2, y0 - 0.3, 0)).parameter.expression = w_expr
    dims.addDistanceDimension(low, high, V_DIM, P(x0 - 0.3, y0 + h / 2, 0)).parameter.expression = h_expr
    return lines


def circle(ctx, sketch, cx_expr, cy_expr, d_expr):
    cx, cy, d = ctx.ev(cx_expr), ctx.ev(cy_expr), ctx.ev(d_expr)
    result = sketch.sketchCurves.sketchCircles.addByCenterRadius(P(cx, cy, 0), d / 2)
    sketch.sketchDimensions.addDiameterDimension(result, P(cx + d, cy + d, 0)).parameter.expression = d_expr
    _locate(ctx, sketch, result.centerSketchPoint, cx_expr, cy_expr)
    return result


def all_profiles(sketch):
    collection = adsk.core.ObjectCollection.create()
    for profile in sketch.profiles:
        collection.add(profile)
    return collection


def extrude(component, profiles, start_expr, distance_expr, operation, name, target=None):
    """Extrude along +Z of the sketch plane from an offset start; expressions keep it parametric."""
    features = component.features.extrudeFeatures
    feature_input = features.createInput(profiles, operation)
    feature_input.setDistanceExtent(False, VI.createByString(distance_expr))
    if start_expr not in ("0", "0 mm", None):
        feature_input.startExtent = adsk.fusion.OffsetStartDefinition.create(VI.createByString(start_expr))
    if target is not None:
        feature_input.participantBodies = [target]
    feature = features.add(feature_input)
    feature.name = name
    return feature


def find_edges(body, predicate):
    """Edges whose bounding box (in mm) satisfies predicate(xmin, xmax, ymin, ymax, zmin, zmax, edge)."""
    collection = adsk.core.ObjectCollection.create()
    for edge in body.edges:
        box = edge.boundingBox
        if predicate(box.minPoint.x * 10, box.maxPoint.x * 10, box.minPoint.y * 10, box.maxPoint.y * 10,
                     box.minPoint.z * 10, box.maxPoint.z * 10, edge):
            collection.add(edge)
    return collection


def fillet(component, edges, radius_expr, name):
    features = component.features.filletFeatures
    feature_input = features.createInput()
    feature_input.edgeSetInputs.addConstantRadiusEdgeSet(edges, VI.createByString(radius_expr), False)
    feature = features.add(feature_input)
    feature.name = name
    return feature


def chamfer(component, edges, distance_expr, name):
    features = component.features.chamferFeatures
    feature_input = features.createInput2()
    feature_input.chamferEdgeSets.addEqualDistanceChamferEdgeSet(edges, VI.createByString(distance_expr), False)
    feature = features.add(feature_input)
    feature.name = name
    return feature



AXES = {"x": 0, "y": 1, "z": 2}


def _axis_of(vector):
    values = [abs(vector.x), abs(vector.y), abs(vector.z)]
    return "xyz"[values.index(max(values))]


def locate_m(ctx, sketch, point, exprs):
    """Dimension a sketch point on any principal plane; exprs maps model axis -> expression."""
    horizontal_axis = _axis_of(sketch.xDirection)
    vertical_axis = _axis_of(sketch.yDirection)
    geometry = point.geometry
    origin = sketch.originPoint
    if abs(geometry.x) > 1e-7:
        _dim_or_align(ctx, sketch, point, H_DIM, exprs[horizontal_axis], P(geometry.x / 2, geometry.y + 0.3, 0))
    else:
        sketch.geometricConstraints.addVerticalPoints(origin, point)
    if abs(geometry.y) > 1e-7:
        _dim_or_align(ctx, sketch, point, V_DIM, exprs[vertical_axis], P(geometry.x + 0.3, geometry.y / 2, 0))
    else:
        sketch.geometricConstraints.addHorizontalPoints(origin, point)


def model_point(ctx, sketch, exprs):
    coordinates = [0.0, 0.0, 0.0]
    for axis, expression in exprs.items():
        coordinates[AXES[axis]] = ctx.ev(expression)
    return sketch.modelToSketchSpace(P(*coordinates))


def circle_m(ctx, sketch, exprs, d_expr):
    centre = model_point(ctx, sketch, exprs)
    diameter = ctx.ev(d_expr)
    result = sketch.sketchCurves.sketchCircles.addByCenterRadius(P(centre.x, centre.y, 0), diameter / 2)
    sketch.sketchDimensions.addDiameterDimension(
        result, P(centre.x + diameter, centre.y + diameter, 0)).parameter.expression = d_expr
    locate_m(ctx, sketch, result.centerSketchPoint, exprs)
    return result


def polygon_m(ctx, sketch, vertices):
    """Closed polygon through model-space vertices (each a dict axis -> expression), every vertex dimensioned."""
    lines = sketch.sketchCurves.sketchLines
    points = [model_point(ctx, sketch, vertex) for vertex in vertices]
    created = []
    previous = None
    first = None
    for index in range(len(points)):
        start = previous.endSketchPoint if previous else P(points[index].x, points[index].y, 0)
        if index == len(points) - 1:
            end = first.startSketchPoint
        else:
            end = P(points[index + 1].x, points[index + 1].y, 0)
        line = lines.addByTwoPoints(start, end)
        if first is None:
            first = line
        previous = line
        created.append(line)
    for line, vertex in zip(created, vertices):
        locate_m(ctx, sketch, line.startSketchPoint, vertex)
    return created


def extrude_axis(component, profiles, sketch, low_expr, length_expr, operation, name, target=None):
    """Extrude a principal-plane sketch between coordinate low and low + length along the plane normal axis."""
    normal = sketch.xDirection.crossProduct(sketch.yDirection)
    sign = normal.x + normal.y + normal.z
    start_expr = low_expr if sign > 0 else "-(%s + %s)" % (low_expr, length_expr)
    return extrude(component, profiles, start_expr, length_expr, operation, name, target)


def ring_profile(sketch):
    """The profile that has an inner loop (annulus between concentric circles)."""
    for profile in sketch.profiles:
        if profile.profileLoops.count == 2:
            return profile
    raise RuntimeError("no annular profile in " + sketch.name)


def circular_edges(body, z_mm, diameter_mm, tolerance=0.02):
    """Full circular edges of a given diameter lying at height z."""
    import math
    collection = adsk.core.ObjectCollection.create()
    for edge in body.edges:
        box = edge.boundingBox
        if abs(box.minPoint.z * 10 - z_mm) > tolerance or abs(box.maxPoint.z * 10 - z_mm) > tolerance:
            continue
        if abs(edge.length * 10 - math.pi * diameter_mm) < 0.05:
            collection.add(edge)
    return collection


def unhealthy(ctx):
    timeline = ctx.design.timeline
    problems = []
    for index in range(timeline.count):
        item = timeline.item(index)
        if item.isGroup:
            continue
        if item.healthState != adsk.fusion.FeatureHealthStates.HealthyFeatureHealthState:
            problems.append("%s: %s" % (item.name, item.errorOrWarningMessage))
    return timeline.count, problems


def report(ctx, prefix_skip="REF_PCB"):
    count, problems = unhealthy(ctx)
    lines = ["timeline items: %d, unhealthy: %s" % (count, problems)]
    for occurrence in ctx.root.allOccurrences:
        if prefix_skip in occurrence.fullPathName:
            continue
        for body in occurrence.bRepBodies:
            box = body.boundingBox
            lines.append("%s / %s: vol %.3f cm3, x %.2f..%.2f y %.2f..%.2f z %.2f..%.2f" % (
                occurrence.component.name[:28], body.name[:24], body.volume,
                box.minPoint.x * 10, box.maxPoint.x * 10, box.minPoint.y * 10, box.maxPoint.y * 10,
                box.minPoint.z * 10, box.maxPoint.z * 10))
    return "\n".join(lines)


def snap(ctx, path, eye_direction, up=(0, 1, 0), width=1600, height=1200, target=None, fit=True):
    """Save a viewport image looking from eye_direction (vector from target towards the eye)."""
    viewport = ctx.app.activeViewport
    camera = viewport.camera
    if target is None:
        target = (ctx.ev("enc_w") / 2, ctx.ev("enc_h") / 2, ctx.ev("enc_d") / 2)
    camera.target = P(*target)
    camera.eye = P(target[0] + eye_direction[0] * 60, target[1] + eye_direction[1] * 60, target[2] + eye_direction[2] * 60)
    camera.upVector = adsk.core.Vector3D.create(*up)
    camera.cameraType = adsk.core.CameraTypes.OrthographicCameraType
    camera.isSmoothTransition = False
    viewport.camera = camera
    if fit:
        viewport.fit()
    viewport.refresh()
    adsk.doEvents()
    viewport.saveAsImageFile(path, width, height)
    return path


def set_visible(ctx, visible_names=None, hidden_names=None):
    """Show/hide occurrences by component name fragment."""
    for occurrence in ctx.root.allOccurrences:
        name = occurrence.component.name
        if hidden_names and any(fragment in name for fragment in hidden_names):
            occurrence.isLightBulbOn = False
        if visible_names and any(fragment in name for fragment in visible_names):
            occurrence.isLightBulbOn = True
