# Outside functions that sculta.lang calls

Generated from the source. Methods on meshes and vectors are matched by name.

## sculta.boolean

```blood
boolean_batch(a: sculta.mesh.PolyMesh, tools: [sculta.mesh.PolyMesh], op: BoolOp, b_name: Option<str>, op_id: u32) -> sculta.mesh.PolyMesh fails { sculta.Error }
boolean_batch_owned_certified(move a: sculta.mesh.PolyMesh, known: Option<(bool, bool)>, tools: [sculta.mesh.PolyMesh], op: BoolOp, b_name: Option<str>, op_id: u32) -> (sculta.mesh.PolyMesh, (bool, bool)) fails { sculta.Error }
boolean_op(a: sculta.mesh.PolyMesh, b: sculta.mesh.PolyMesh, op: BoolOp, b_name: Option<str>, op_id: u32) -> sculta.mesh.PolyMesh fails { sculta.Error }
boolean_op_owned_certified(move a: sculta.mesh.PolyMesh, known: Option<(bool, bool)>, b: sculta.mesh.PolyMesh, op: BoolOp, b_name: Option<str>, op_id: u32) -> (sculta.mesh.PolyMesh, (bool, bool)) fails { sculta.Error }
take_tool_nudges(mut m: sculta.mesh.PolyMesh) -> Vec<ToolNudge>
union_components(m: sculta.mesh.PolyMesh, op_id: u32) -> sculta.mesh.PolyMesh fails { sculta.Error }
```

## sculta.curves

```blood
SketchPlane.parse(s: str) -> SketchPlane fails { sculta.Error }
eval_bezier_3d(ctrl: [sculta.math.Vec3], segs_in: u64) -> Vec<sculta.math.Vec3> fails { sculta.Error }
eval_catmull_rom_3d(pts: [sculta.math.Vec3], segs_per_span: u64, closed: bool) -> Vec<sculta.math.Vec3> fails { sculta.Error }
eval_nurbs_3d(ctrl: [sculta.math.Vec3], weights: Option<[f64]>, degree: u64, segs_in: u64) -> Vec<sculta.math.Vec3> fails { sculta.Error }
fillet_2d_per_corner(pts_in: [(f64, f64, f64)], segs_in: u64, closed: bool) -> Vec<(f64, f64)> fails { sculta.Error }
make_extrude_2d_with_holes(outer_in: [(f64, f64)], holes_in: [Vec<(f64, f64)>], z0: f64, z1: f64, op_id: u32) -> sculta.mesh.PolyMesh fails { sculta.Error }
make_lens_2d(a: f64, b: f64, segs: u64) -> Vec<(f64, f64)> fails { sculta.Error }
make_superellipse_2d(a: f64, b: f64, exp_n: f64, segs_in: u64) -> Vec<(f64, f64)> fails { sculta.Error }
make_sweep_advanced_ex(profile_2d: [(f64, f64)], path: [sculta.math.Vec3], scale_end: f64, scales: Option<[f64]>, twist_deg: f64, closed: bool, up: Option<sculta.math.Vec3>, cap: SweepCap, op_id: u32) -> sculta.mesh.PolyMesh fails { sculta.Error }
make_tube_tapered(points: [sculta.math.Vec3], radius: f64, ring_segs: u64, closed_in: bool, scale_end: f64, scales: Option<[f64]>, cap: SweepCap, op_id: u32) -> sculta.mesh.PolyMesh fails { sculta.Error }
orient_extrude_2d_plane(mut mesh: sculta.mesh.PolyMesh, plane: SketchPlane)
```

## sculta.deform

```blood
SurfaceAnchor.parse(s: str) -> SurfaceAnchor fails { sculta.Error }
SurfaceMapMode.parse(s: str) -> SurfaceMapMode fails { sculta.Error }
deform_curve_subdivs(mesh: sculta.mesh.PolyMesh, path: [sculta.math.Vec3], axis: u8, subdivs: u64, op_id: u32) -> sculta.mesh.PolyMesh fails { sculta.Error }
deform_lattice(mesh: sculta.mesh.PolyMesh, corners: [sculta.math.Vec3], op_id: u32) -> sculta.mesh.PolyMesh fails { sculta.Error }
deform_noise(mesh: sculta.mesh.PolyMesh, amount: f64, scale: f64, octaves: u64, seed: u64, op_id: u32) -> sculta.mesh.PolyMesh fails { sculta.Error }
deform_shear(mesh: sculta.mesh.PolyMesh, axis: u8, dir: u8, factor: f64, subdivs: u64, op_id: u32) -> sculta.mesh.PolyMesh fails { sculta.Error }
deform_simple(mesh: sculta.mesh.PolyMesh, mode: str, axis: u8, angle_deg: f64, factor: f64, subdivs: u64, op_id: u32) -> sculta.mesh.PolyMesh fails { sculta.Error }
map_surface(detail: sculta.mesh.PolyMesh, target: sculta.mesh.PolyMesh, params: MapSurfaceParams, op_id: u32) -> sculta.mesh.PolyMesh fails { sculta.Error }
noise3(x: f64, y: f64, z: f64, seed: u64) -> f64
solidify_mesh(mesh: sculta.mesh.PolyMesh, thickness: f64, offset: f64, open_top: bool, op_id: u32) -> sculta.mesh.PolyMesh fails { sculta.Error }
```

## sculta.features

```blood
extract_features(mesh: sculta.mesh.PolyMesh) -> MeshFeatures
```

## sculta.import

```blood
GlbImportWarnings.default() -> GlbImportWarnings
union_glb_parts(parts: [(str, sculta.mesh.PolyMesh)]) -> sculta.mesh.PolyMesh fails { sculta.Error }
```

## sculta.instancing

```blood
Trs.from_translation_rot_deg_scale(t: sculta.math.Vec3, rot: sculta.math.Vec3, scale: sculta.math.Vec3) -> Trs
```

## sculta.invariants

```blood
MeshInvariants.compute(m: sculta.mesh.PolyMesh) -> MeshInvariants
```

## sculta.math

```blood
Aabb.center(b: Aabb) -> Vec3
Aabb.empty() -> Aabb
Aabb.include(mut b: Aabb, p: Vec3)
Aabb.is_valid(b: Aabb) -> bool
Aabb.overlaps(a: Aabb, b: Aabb, eps: f64) -> bool
Aabb.size(b: Aabb) -> Vec3
Vec3.add(a: Vec3, b: Vec3) -> Vec3
Vec3.at(a: Vec3, axis: u64) -> f64
Vec3.dot(a: Vec3, b: Vec3) -> f64
Vec3.is_finite(a: Vec3) -> bool
Vec3.len_sq(a: Vec3) -> f64
Vec3.max(a: Vec3, b: Vec3) -> Vec3
Vec3.min(a: Vec3, b: Vec3) -> Vec3
Vec3.mul(a: Vec3, s: f64) -> Vec3
Vec3.normalized(a: Vec3) -> Vec3
Vec3.sub(a: Vec3, b: Vec3) -> Vec3
to_degrees(rad: f64) -> f64
to_radians(deg: f64) -> f64
v3(x: f64, y: f64, z: f64) -> Vec3
```

## sculta.mesh

```blood
DecalAnchor.try_new(move name: str, origin: sculta.math.Vec3, normal: sculta.math.Vec3, up: Option<sculta.math.Vec3>, size: [f64; 3], move mode: Option<str>) -> DecalAnchor fails { sculta.Error }
Pivot.parse(name: str) -> Pivot fails { sculta.Error }
PolyMesh.aabb(m: PolyMesh) -> sculta.math.Aabb
PolyMesh.add_decal_anchor(mut m: PolyMesh, move anchor: DecalAnchor)
PolyMesh.add_intent(mut m: PolyMesh, intent: str) fails { sculta.Error }
PolyMesh.append_mesh(mut m: PolyMesh, o: PolyMesh)
PolyMesh.assign_material(mut m: PolyMesh, move mat: Material, tag_filter: Option<str>)
PolyMesh.compute_corner_normals_flat(m: PolyMesh) -> (Vec<sculta.math.Vec3>, Vec<u64>)
PolyMesh.face_normal(m: PolyMesh, fi: u64) -> sculta.math.Vec3
PolyMesh.infer_radial_axis(m: PolyMesh) -> (sculta.math.Vec3, sculta.math.Vec3)
PolyMesh.new() -> PolyMesh
PolyMesh.rotate_deg(mut m: PolyMesh, rx: f64, ry: f64, rz: f64)
PolyMesh.scale(mut m: PolyMesh, s: sculta.math.Vec3)
PolyMesh.set_smooth_spans(mut m: PolyMesh, move spans: Vec<SmoothSpan>)
PolyMesh.set_tangent_mode(mut m: PolyMesh, mode: Option<TangentMode>)
PolyMesh.translate(mut m: PolyMesh, delta: sculta.math.Vec3)
display(x: f64) -> str
display32(x: f32) -> str
```

## sculta.op_cache

```blood
OpKeyBuilder.new() -> OpKeyBuilder
```

## sculta.ops

```blood
VColorParams.default() -> VColorParams
array_linear_bounded(m: sculta.mesh.PolyMesh, count: u64, step: sculta.math.Vec3, union_all: bool, max_faces: u64, op_id: u32) -> sculta.mesh.PolyMesh fails { sculta.Error }
array_radial_ex_bounded(m: sculta.mesh.PolyMesh, count: u64, radius: f64, axis: u8, union_all: bool, max_faces: u64, op_id: u32) -> sculta.mesh.PolyMesh fails { sculta.Error }
bevel_edges_with_shape(m: sculta.mesh.PolyMesh, sel: sculta.selector.EdgeSelector, width: f64, segments: u64, shape: f64, op_id: u32) -> (sculta.mesh.PolyMesh, Option<str>) fails { sculta.Error }
conform_profile_onto_mesh(profile: [(f64, f64)], target: sculta.mesh.PolyMesh, ray: sculta.math.Vec3, thickness: f64, offset: f64, op_id: u32) -> sculta.mesh.PolyMesh fails { sculta.Error }
convex_hull_points(points: [sculta.math.Vec3], op_id: u32) -> sculta.mesh.PolyMesh fails { sculta.Error }
count_sharp_dihedral_edges(m: sculta.mesh.PolyMesh, deg: f64) -> (u64, u64)
decimate_mesh(m: sculta.mesh.PolyMesh, target_ratio: f64, target_faces: Option<u64>, op_id: u32) -> sculta.mesh.PolyMesh fails { sculta.Error }
extract_mesh_imprint_segments(m: sculta.mesh.PolyMesh) -> Vec<((f64, f64), (f64, f64))> fails { sculta.Error }
extrude_faces(m: sculta.mesh.PolyMesh, sel: sculta.selector.FaceSelector, dist: f64, dir: Option<sculta.math.Vec3>, op_id: u32) -> sculta.mesh.PolyMesh fails { sculta.Error }
grid_on_faces(m: sculta.mesh.PolyMesh, selector: sculta.selector.FaceSelector, opts: FaceGridOptions, op_id: u32) -> sculta.mesh.PolyMesh fails { sculta.Error }
imprint_curves_on_faces(m: sculta.mesh.PolyMesh, curves: [ImprintCurve], selector: Option<sculta.selector.FaceSelector>, tag: str, op_id: u32) -> sculta.mesh.PolyMesh fails { sculta.Error }
inset_faces(m: sculta.mesh.PolyMesh, sel: sculta.selector.FaceSelector, amount: f64, depth: f64, op_id: u32) -> sculta.mesh.PolyMesh fails { sculta.Error }
mirror_mesh(m: sculta.mesh.PolyMesh, axis: u8, union_with_orig: bool, op_id: u32) -> sculta.mesh.PolyMesh fails { sculta.Error }
offset_mesh(m: sculta.mesh.PolyMesh, distance: f64, op_id: u32) -> sculta.mesh.PolyMesh fails { sculta.Error }
op_vcolor(m: sculta.mesh.PolyMesh, p: VColorParams) -> sculta.mesh.PolyMesh fails { sculta.Error }
scatter_points(m: sculta.mesh.PolyMesh, count: u64, seed: u64, selector: Option<sculta.selector.FaceSelector>) -> Vec<sculta.math.Vec3> fails { sculta.Error }
shell_solid(m: sculta.mesh.PolyMesh, thickness: f64, open_top: bool, op_id: u32) -> sculta.mesh.PolyMesh fails { sculta.Error }
subsurf_catmull_clark_with_seam_creases(m: sculta.mesh.PolyMesh, levels: u64, crease_deg: Option<f64>, crease_seams: bool, op_id: u32) -> sculta.mesh.PolyMesh
```

## sculta.primitives

```blood
LoftInterp.parse(s: str) -> LoftInterp fails { sculta.Error }
icosphere_face_count(subdiv: u64) -> u64
make_arc_tube(center: sculta.math.Vec3, rx: f64, rz: f64, start_deg: f64, end_deg: f64, tube_r: f64, arc_segs: u64, ring_segs: u64, op_id: u32) -> sculta.mesh.PolyMesh fails { sculta.Error }
make_bevel_gear(teeth: u64, module: f64, cone_angle_deg: f64, face_width: f64, pressure_angle_deg: f64, bore: f64, op_id: u32) -> sculta.mesh.PolyMesh fails { sculta.Error }
make_box(sx: f64, sy: f64, sz: f64, op_id: u32) -> sculta.mesh.PolyMesh
make_capsule(r: f64, h: f64, segs_in: u64, axis: str, op_id: u32) -> sculta.mesh.PolyMesh fails { sculta.Error }
make_cone(r_bot: f64, r_top: f64, height: f64, segs: u64, op_id: u32) -> sculta.mesh.PolyMesh
make_cone_with_max_segs(r_bot: f64, r_top: f64, height: f64, segs: u64, max_segs: u64, op_id: u32) -> sculta.mesh.PolyMesh
make_cylinder(radius: f64, height: f64, segs: u64, op_id: u32) -> sculta.mesh.PolyMesh
make_cylinder_with_max_segs(radius: f64, height: f64, segs: u64, max_segs: u64, op_id: u32) -> sculta.mesh.PolyMesh
make_ellipsoid(rx: f64, ry: f64, rz: f64, segs: u64, rings: u64, op_id: u32) -> sculta.mesh.PolyMesh fails { sculta.Error }
make_extrude_2d(pts_2d: [(f64, f64)], z0: f64, z1: f64, op_id: u32) -> sculta.mesh.PolyMesh fails { sculta.Error }
make_facets(points: [sculta.math.Vec3], faces: [Vec<u64>], thickness: Option<f64>, offset: f64, face_tags: Option<[str]>, op_id: u32) -> sculta.mesh.PolyMesh fails { sculta.Error }
make_gear_helical(teeth: u64, module: f64, height: f64, pressure_angle_deg: f64, bore: f64, helix_deg: f64, helix_steps: Option<u64>, op_id: u32) -> sculta.mesh.PolyMesh fails { sculta.Error }
make_gear_internal(teeth: u64, module: f64, height: f64, pressure_angle_deg: f64, rim_thickness: f64, op_id: u32) -> sculta.mesh.PolyMesh fails { sculta.Error }
make_heightfield_from_grid(heights: [Vec<f64>], cell_x: f64, cell_y: f64, base_z: f64, z_scale: f64, op_id: u32) -> sculta.mesh.PolyMesh fails { sculta.Error }
make_icosphere(radius: f64, subdiv_in: u64, op_id: u32) -> sculta.mesh.PolyMesh
make_loft_interp(sections: [(f64, Vec<(f64, f64)>)], segs_in: u64, thickness: f64, align: bool, interp: LoftInterp, steps: u64, op_id: u32) -> sculta.mesh.PolyMesh fails { sculta.Error }
make_nurbs_surface(ctrl: [Vec<sculta.math.Vec3>], weights: Option<[Vec<f64>]>, degree_u: u64, degree_v: u64, tol: f64, thickness: f64, wrap_u: bool, op_id: u32) -> sculta.mesh.PolyMesh fails { sculta.Error }
make_pipe_with_max_segs(r_out: f64, r_in: f64, height: f64, segs_in: u64, max_segs: u64, op_id: u32) -> sculta.mesh.PolyMesh fails { sculta.Error }
make_revolve_with_max_segs(profile: [(f64, f64)], segs_in: u64, max_segs: u64, op_id: u32) -> (sculta.mesh.PolyMesh, Option<str>) fails { sculta.Error }
make_revolve_with_warning(profile: [(f64, f64)], segs: u64, op_id: u32) -> (sculta.mesh.PolyMesh, Option<str>) fails { sculta.Error }
make_sheet(grid: [Vec<sculta.math.Vec3>], thickness: f64, wrap_u: bool, op_id: u32) -> sculta.mesh.PolyMesh fails { sculta.Error }
make_sheet_open(grid: [Vec<sculta.math.Vec3>], wrap_u: bool, op_id: u32) -> sculta.mesh.PolyMesh fails { sculta.Error }
make_sphere(radius: f64, u_segs: u64, v_segs: u64, op_id: u32) -> sculta.mesh.PolyMesh
make_sphere_with_max_segs(radius: f64, u_in: u64, v_in: u64, max_u: u64, max_v: u64, op_id: u32) -> sculta.mesh.PolyMesh
make_sweep_with_up(profile_2d: [(f64, f64)], path: [sculta.math.Vec3], closed: bool, up: Option<sculta.math.Vec3>, op_id: u32) -> sculta.mesh.PolyMesh fails { sculta.Error }
make_text_3d(text: str, height: f64, depth: f64, op_id: u32) -> sculta.mesh.PolyMesh fails { sculta.Error }
make_thread(r_minor: f64, r_major: f64, pitch: f64, turns: f64, segs_per_turn: u64, op_id: u32) -> sculta.mesh.PolyMesh fails { sculta.Error }
make_torus(major_r: f64, minor_r: f64, major_segs: u64, minor_segs: u64, op_id: u32) -> sculta.mesh.PolyMesh
make_torus_with_max_segs(major_r: f64, minor_r: f64, major_in: u64, minor_in: u64, max_major: u64, max_minor: u64, op_id: u32) -> sculta.mesh.PolyMesh
make_tube(points: [sculta.math.Vec3], radius: f64, ring_segs: u64, closed_in: bool, op_id: u32) -> sculta.mesh.PolyMesh fails { sculta.Error }
make_worm(module: f64, starts: u64, length: f64, pitch_radius: f64, op_id: u32) -> sculta.mesh.PolyMesh fails { sculta.Error }
parse_esri_ascii_grid(text: str) -> (Vec<Vec<f64>>, f64) fails { sculta.Error }
segs_for_chord_tol(radius: f64, chord_tol: f64, requested: u64, max_segs: u64) -> (u64, bool)
validate_torus_radii(major: f64, minor: f64) fails { sculta.Error }
```

## sculta.remesh

```blood
bisect_mesh(mesh: sculta.mesh.PolyMesh, normal: sculta.math.Vec3, offset: f64, clear_inner: bool, op_id: u32) -> sculta.mesh.PolyMesh fails { sculta.Error }
remesh_voxel(mesh: sculta.mesh.PolyMesh, voxel_size: f64, op_id: u32) -> sculta.mesh.PolyMesh fails { sculta.Error }
```

## sculta.repair

```blood
repair_mesh(mesh: sculta.mesh.PolyMesh, opts: RepairOptions) -> (sculta.mesh.PolyMesh, RepairReport)
```

## sculta.scene

```blood
Scene.abort_transaction(mut s: Scene, tx: SceneTransaction)
Scene.accept_boolean_nudges(mut s: Scene, context: str, part: str, events: [sculta.boolean.ToolNudge]) fails { SceneError }
Scene.accept_boolean_nudges_with_operands(mut s: Scene, context: str, part: str, operand_pair: Option<str>, events: [sculta.boolean.ToolNudge]) fails { SceneError }
Scene.add_camera(mut s: Scene, move cam: SceneCamera)
Scene.add_instances(mut s: Scene, name: str, move proto: sculta.mesh.PolyMesh, transforms: [sculta.instancing.Trs], group: Option<str>) -> u64 fails { SceneError }
Scene.add_light(mut s: Scene, move light: SceneLight)
Scene.add_part_decal_anchor(mut s: Scene, part: Option<str>, move anchor: sculta.mesh.DecalAnchor) fails { SceneError }
Scene.align_bottom_z(mut s: Scene, target: str, z_val: f64) -> sculta.invariants.MeshInvariants fails { SceneError }
Scene.begin_transaction(mut s: Scene) -> SceneTransaction
Scene.bevel(mut s: Scene, target: str, sel: sculta.selector.EdgeSelector, width: f64, segments: u64) -> sculta.invariants.MeshInvariants fails { SceneError }
Scene.boolean_parts(mut s: Scene, target: str, other: str, op_kind: sculta.boolean.BoolOp, keep_other: bool) -> sculta.invariants.MeshInvariants fails { SceneError }
Scene.cached_op(mut s: Scene, key: sculta.op_cache.OpKey) -> Option<sculta.op_cache.OpResult>
Scene.cameras(s: Scene) -> [SceneCamera]
Scene.checkpoint(mut s: Scene, name: str)
Scene.chord_tol(s: Scene) -> Option<f64>
Scene.extrude(mut s: Scene, target: str, sel: sculta.selector.FaceSelector, dist: f64, dir: Option<sculta.math.Vec3>) -> sculta.invariants.MeshInvariants fails { SceneError }
Scene.features(s: Scene, part: Option<str>) -> (str, sculta.features.MeshFeatures) fails { SceneError }
Scene.get_part(s: Scene, name: str) -> view sculta.mesh.PolyMesh fails { SceneError }
Scene.has_op_cache(s: Scene) -> bool
Scene.has_part(s: Scene, name: str) -> bool
Scene.import_glb_scene_with_warnings(mut s: Scene, path: str, yup: Option<bool>, keep_frames: bool, mut warnings: sculta.import.GlbImportWarnings) -> Vec<str> needs { std.sys.Fs } fails { SceneError }
Scene.inset(mut s: Scene, target: str, sel: sculta.selector.FaceSelector, amount: f64, depth: f64) -> sculta.invariants.MeshInvariants fails { SceneError }
Scene.last_part_name(s: Scene) -> Option<str>
Scene.lights(s: Scene) -> [SceneLight]
Scene.load_asset_mesh_with_warnings(s: Scene, path_or_key: str, yup: Option<bool>, mut warnings: sculta.import.GlbImportWarnings) -> sculta.mesh.PolyMesh needs { std.sys.Fs } fails { sculta.Error }
Scene.load_glb_parts_with_warnings(s: Scene, path_or_key: str, yup: Option<bool>, mut warnings: sculta.import.GlbImportWarnings) -> Vec<(str, sculta.mesh.PolyMesh)> needs { std.sys.Fs } fails { sculta.Error }
Scene.load_include_text(s: Scene, path_or_key: str, base_dir: Option<str>) -> (str, str, Option<str>) needs { std.sys.Fs } fails { sculta.Error }
Scene.mark_consumed_operand(mut s: Scene, name: str)
Scene.mirror(mut s: Scene, target: str, axis: u8, union_with_orig: bool) -> sculta.invariants.MeshInvariants fails { SceneError }
Scene.next_op(mut s: Scene) -> u32
Scene.observe_with_pre_snapshot(s: Scene, elapsed_ms: f64, prev: [(str, PartObserveSnap)]) -> Observation
Scene.op_key(s: Scene, move key: sculta.op_cache.OpKeyBuilder) -> Option<sculta.op_cache.OpKey>
Scene.op_mark(s: Scene) -> OpMark
Scene.part_names(s: Scene) -> Vec<str>
Scene.placed_nodes(s: Scene) -> Vec<sculta.instancing.SceneExportNode> from { s }
Scene.push_note(mut s: Scene, note: str)
Scene.push_section(mut s: Scene, part: str, move report: sculta.spatial.SectionReport)
Scene.push_warning(mut s: Scene, warn: str)
Scene.read_sandboxed_asset_bytes(s: Scene, path_or_key: str) -> Vec<u8> needs { std.sys.Fs } fails { sculta.Error }
Scene.record_chord_cap_exceeded(mut s: Scene, msg: str)
Scene.remove_part(mut s: Scene, name: str) fails { SceneError }
Scene.require_unperturbed_session(s: Scene) fails { SceneError }
Scene.rollback(mut s: Scene, name: str) fails { SceneError }
Scene.scalars(s: Scene) -> [(str, f64)]
Scene.script_dir(s: Scene) -> Option<str>
Scene.set_chord_tol(mut s: Scene, tol: Option<f64>)
Scene.set_group_pivot(mut s: Scene, group: str, pivot: sculta.mesh.Pivot) fails { SceneError }
Scene.set_part(mut s: Scene, name: str, move mesh: sculta.mesh.PolyMesh) -> sculta.invariants.MeshInvariants fails { SceneError }
Scene.set_part_group(mut s: Scene, name: str, group: str) fails { SceneError }
Scene.set_scalar(mut s: Scene, name: str, val: f64)
Scene.shell(mut s: Scene, target: str, thickness: f64, open_top: bool) -> sculta.invariants.MeshInvariants fails { SceneError }
Scene.store_op(mut s: Scene, move key: sculta.op_cache.OpKey, mark: OpMark, result: sculta.op_cache.OpResult)
Scene.subsurf(mut s: Scene, target: str, levels: u64) -> sculta.invariants.MeshInvariants fails { SceneError }
Scene.take_notes(mut s: Scene) -> Vec<str>
Scene.take_warnings(mut s: Scene) -> Vec<str>
Scene.total_instance_count(s: Scene) -> u64
Scene.transform(mut s: Scene, target: str, translate: sculta.math.Vec3, rotate_deg: sculta.math.Vec3, scale: sculta.math.Vec3) -> sculta.invariants.MeshInvariants fails { SceneError }
Scene.try_get_part(s: Scene, name: str) -> Option<view sculta.mesh.PolyMesh>
Scene.undo(mut s: Scene) fails { SceneError }
```

## sculta.sdf_blend

```blood
smooth_boolean(a: sculta.mesh.PolyMesh, b: sculta.mesh.PolyMesh, op: SmoothBoolOp, radius: f64, voxel_size: f64, op_id: u32) -> sculta.mesh.PolyMesh fails { sculta.Error }
```

## sculta.selector

```blood
EdgeSelector.parse_simple(text: str) -> EdgeSelector fails { sculta.Error }
FaceSelector.parse_simple(text: str) -> FaceSelector fails { sculta.Error }
```

## sculta.sketch2d

```blood
JoinStyle2d.parse(s: str) -> JoinStyle2d fails { sculta.Error }
boolean_2d(region_a: [Vec<(f64, f64)>], region_b: [Vec<(f64, f64)>], op: BoolOp2d) -> Vec<Vec<(f64, f64)>> fails { sculta.Error }
chamfer_2d(pts: [(f64, f64)], dist: f64) -> Vec<(f64, f64)> fails { sculta.Error }
circle_2d(r: f64, center: (f64, f64), segs: u64) -> Vec<(f64, f64)> fails { sculta.Error }
ellipse_2d(rx: f64, ry: f64, center: (f64, f64), segs: u64) -> Vec<(f64, f64)> fails { sculta.Error }
extrude_region_2d(loops: [Vec<(f64, f64)>], z0: f64, z1: f64, op_id: u32) -> sculta.mesh.PolyMesh fails { sculta.Error }
fillet_2d(pts: [(f64, f64)], radius: f64, segs: u64) -> Vec<(f64, f64)> fails { sculta.Error }
offset_2d(pts: [(f64, f64)], delta: f64, join: JoinStyle2d, segs: u64) -> Vec<Vec<(f64, f64)>> fails { sculta.Error }
rect_2d(w: f64, h: f64, center: (f64, f64), radius: f64, segs: u64) -> Vec<(f64, f64)> fails { sculta.Error }
regpoly_2d(sides: u64, r: f64, center: (f64, f64), rot_deg: f64) -> Vec<(f64, f64)> fails { sculta.Error }
slot_2d(length: f64, width: f64, center: (f64, f64), segs: u64) -> Vec<(f64, f64)> fails { sculta.Error }
```

## sculta.spatial

```blood
align_mesh(mut mesh: sculta.mesh.PolyMesh, axis: u32, mode: str, target: f64) fails { sculta.Error }
clearance(a: sculta.mesh.PolyMesh, b: sculta.mesh.PolyMesh) -> ClearanceReport
clearance_analytic(a: sculta.mesh.PolyMesh, b: sculta.mesh.PolyMesh) -> AnalyticClearanceReport
is_assembly_connected(parts: [(str, sculta.mesh.PolyMesh)], tol: Option<f64>) -> (bool, u64)
place_on_mesh(mut mesh: sculta.mesh.PolyMesh, base: sculta.mesh.PolyMesh, gap: f64)
section_z(mesh: sculta.mesh.PolyMesh, z: f64) -> SectionReport
slide_clearance( moving: sculta.mesh.PolyMesh, obstacle: sculta.mesh.PolyMesh, dir: sculta.math.Vec3, dist: f64, steps: u64, tol_dist: f64, ) -> SweepClearanceReport fails { sculta.Error }
swing_clearance( moving: sculta.mesh.PolyMesh, obstacle: sculta.mesh.PolyMesh, origin: sculta.math.Vec3, axis: sculta.math.Vec3, deg: f64, steps: u64, tol_deg: f64, ) -> SweepClearanceReport fails { sculta.Error }
```

## sculta.ttf

```blood
make_text_3d_ttf(text: str, font_bytes: [u8], height: f64, depth: f64, op_id: u32) -> sculta.mesh.PolyMesh fails { sculta.Error }
```

## sculta.units

```blood
Unit.parse(s: str) -> Unit fails { sculta.Error }
```

## sculta.uv

```blood
box_uv_project_ex(mut mesh: sculta.mesh.PolyMesh, scale: f64, axis: Option<u8>, rect: Option<[f64; 4]>) fails { sculta.Error }
unwrap_lscm(mut mesh: sculta.mesh.PolyMesh, angle_deg: f64, margin: f32) -> UvStats fails { sculta.Error }
```

## Methods on results and keys

```blood
sculta.features.MeshFeatures.summary(f: MeshFeatures, name: str, unit: sculta.units.Unit) -> str
sculta.import.GlbImportWarnings.message(w: GlbImportWarnings) -> Option<str>
sculta.op_cache.OpKeyBuilder.float(mut k: OpKeyBuilder, x: f64)
sculta.op_cache.OpKeyBuilder.mesh(mut k: OpKeyBuilder, m: sculta.mesh.PolyMesh)
sculta.op_cache.OpKeyBuilder.reject(mut k: OpKeyBuilder)
sculta.op_cache.OpKeyBuilder.text(mut k: OpKeyBuilder, s: str)
sculta.op_cache.OpKeyBuilder.word(mut k: OpKeyBuilder, x: u64)
sculta.repair.RepairReport.summary(r: RepairReport, name: str) -> str
sculta.scene.SceneError.text(e: SceneError) -> str
sculta.selector.EdgeSelector.select(s: EdgeSelector, m: sculta.mesh.PolyMesh) -> Vec<(u64, u64)>
sculta.selector.FaceSelector.select(s: FaceSelector, m: sculta.mesh.PolyMesh) -> Vec<u64>
sculta.spatial.SweepClearanceReport.summary(r: SweepClearanceReport, kind: str, moving: str, obstacle: str, unit: str) -> str
sculta.spatial.SectionReport.summary(r: SectionReport, name: str) -> str
sculta.spatial.AnalyticClearanceReport.summary(r: AnalyticClearanceReport, a_name: str, b_name: str) -> str
sculta.spatial.ClearanceReport.summary(r: ClearanceReport, a_name: str, b_name: str) -> str
```

## Types

`sculta.boolean.BoolOp`, `sculta.boolean.ToolNudge`, `sculta.curves.SketchPlane`, `sculta.curves.SweepCap`, `sculta.deform.MapSurfaceParams`, `sculta.deform.SurfaceAnchor`, `sculta.deform.SurfaceMapMode`, `sculta.import.GlbImportWarnings`, `sculta.instancing.Trs`, `sculta.invariants.MeshInvariants`, `sculta.math.Aabb`, `sculta.math.Vec3`, `sculta.math.ZERO`, `sculta.mesh.DEFAULT_SMOOTH_ANGLE_DEG`, `sculta.mesh.DecalAnchor`, `sculta.mesh.Material`, `sculta.mesh.Pivot`, `sculta.mesh.PolyMesh`, `sculta.mesh.Texture`, `sculta.op_cache.OpKey`, `sculta.op_cache.OpKeyBuilder`, `sculta.op_cache.OpResult`, `sculta.ops.FaceGridOptions`, `sculta.ops.ImprintCurve`, `sculta.ops.VColorParams`, `sculta.primitives.LoftInterp`, `sculta.primitives.MAX_CHORD_SEGS`, `sculta.primitives.MAX_ICOSPHERE_SUBDIV`, `sculta.primitives.THREAD_MAX_RINGS`, `sculta.primitives.THREAD_RINGS_PER_PITCH`, `sculta.repair.RepairOptions`, `sculta.scene.Checks`, `sculta.scene.Observation`, `sculta.scene.Scene`, `sculta.scene.SceneCamera`, `sculta.scene.SceneError`, `sculta.scene.SceneLight`, `sculta.scene.SceneLightKind`, `sculta.sdf_blend.SmoothBoolOp`, `sculta.selector.EdgeSelector`, `sculta.selector.FaceSelector`, `sculta.sketch2d.BoolOp2d`, `sculta.sketch2d.JoinStyle2d`, `sculta.units.Unit`
