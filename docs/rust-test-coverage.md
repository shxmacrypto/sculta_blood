# What became of the Rust tests

Every test of `crates/`, by what it checks, not by its name. Made before the removal of `crates/`.

- **covered**: a Blood test or a golden script checks the same thing, or the Rust test ran against the Blood program.
- **ported**: added for this list, as golden scripts in `tests/golden/scripts/port_*` or a Blood test.
- **n/a**: does not apply to the Blood code. The reason is given.
- **gap**: not checked in Blood. Not ported.

How much each row is worth differs. A row that names one Blood test came from an automatic match of names, calls and literals; these were not all read. A row that names modules was judged by reading the Rust assertions against the Blood test names, not every test body. A golden script compares what `sculta eval` answers, not internal state the Rust test may also have asserted.

The golden set is checked by `python tests/golden.py`.

| Crate | Rust tests | covered | ported | n/a | gap |
|---|---|---|---|---|---|
| sculta-cad | 46 | 45 | 0 | 1 | 0 |
| sculta-cli | 45 | 43 | 0 | 2 | 0 |
| sculta-core | 616 | 415 | 31 | 136 | 34 |
| sculta-fem | 9 | 9 | 0 | 0 | 0 |
| sculta-lang | 326 | 304 | 17 | 3 | 2 |
| sculta-mcp | 28 | 28 | 0 | 0 | 0 |
| sculta-print | 98 | 95 | 0 | 2 | 1 |
| sculta-server | 8 | 6 | 0 | 2 | 0 |
| sculta-sheet | 2 | 2 | 0 | 0 | 0 |
| sculta-wasm | 2 | 0 | 0 | 2 | 0 |
| **all** | 1180 | 947 | 48 | 148 | 37 |

## Gaps

- a triangle under one micrometre keeps its place in GLB: no Blood test (1 test)
- instance detection statistics and the choice of pack strategy: exports are covered, the counters are not (3 tests)
- a face that repeats an index reports not watertight: covered in part by core/invariants (1 test)
- stack depth of the overlap check on exponentially placed shells: no Blood test (1 test)
- an export writes exactly the triangles of a bevelled part: no Blood test (1 test)
- an input that already overlaps still reaches the exact face goal: no Blood test (1 test)
- features after an STL and GLB round trip, and flat rim chamfers read as planes: no Blood test (2 tests)
- random bore plates, oblique cylinders and no false cylinders: core/features has fixed cases only (4 tests)
- time of the overlap check on thousands of shells: no limit is tested (2 tests)
- section loops at metre and millimetre scale: core/spatial counts loops at one scale (1 test)
- importers share one tag allocation: a Rust memory detail, tags themselves are checked (1 test)
- pairing of planar triangles across a hinge: used by GLB export, no direct Blood test (2 tests)
- bevel miter creases in the preview at 25 and 40 degrees: no Blood test (1 test)
- the lint codes listed in the documentation are not compared with the code (2 tests)
- normals across cache groups, weighted corners, coplanar seeds and slivers: core/mesh_ops checks the common cases only (5 tests)
- UV unwrap of very long tubes without folds: core/uv checks folds on other shapes (1 test)
- time of the check on a thousand shells: correctness is in core/boolean/soundness (1 test)
- distinct samplers, image format refusals and aliased image budgets: no Blood test (3 tests)
- DAE without a POSITION input: no Blood test (1 test)
- a lattice mast of crossing beams: no Blood test (boolean kernel) (1 test)
- non-finite sizes refused by every kernel operation: core/primitives checks boxes only (1 test)
- box query with a negative margin and a deep tree: no Blood test (1 test)

## Every test


### sculta-cad/tests/cad_benchmark.rs

| Test | Status | Where or why |
|---|---|---|
| `issue_884_workplane_tracks_slope_edit_chamfer_and_detects_face_split` | covered | cad/workplane tests |
| `issue_885_hinged_lid_joint_travel_limits_and_stop_collision` | covered | cad/joints |
| `issue_887_analytic_trimmed_solid_exact_ring_volume_and_strict_step` | covered | cad/cad |
| `issue_888_end_to_end_mechanical_cad_benchmark_suite` | covered | composed of 883 to 887, each covered by cad/sketch, workplane, joints and cad |

### sculta-cad/tests/cad_pipeline.rs

| Test | Status | Where or why |
|---|---|---|
| `step_analytic_export_and_import_roundtrip_preserves_colors_and_assembly` | covered | the Rust test itself, run against the Blood program |
| `nurbs_coons_patch_evaluates_and_tessellates` | covered | the Rust test itself, run against the Blood program |
| `cnc_dfm_audits_bore_aspect_ratio_and_clean_flange` | covered | the Rust test itself, run against the Blood program |
| `iso_286_fits_and_metric_fasteners` | covered | the Rust test itself, run against the Blood program |
| `parametric_schema_extraction_bounds_and_override_eval` | covered | the Rust test itself, run against the Blood program |
| `spatial_surface_probe_and_named_anchor_verification` | covered | the Rust test itself, run against the Blood program |
| `mcp_jsonrpc_lists_tools_and_executes_cad_calls` | covered | the Rust test itself, run against the Blood program |
| `cli_binary_fit_and_hardware_json_succeed` | covered | the Rust test itself, run against the Blood program |
| `an_incomplete_step_import_lists_what_is_missing` | covered | the Rust test itself, run against the Blood program |
| `the_step_import_tool_reports_the_same_defects` | covered | the Rust test itself, run against the Blood program |
| `the_cli_writes_an_incomplete_step_import_only_when_told_to` | covered | the Rust test itself, run against the Blood program |
| `mcp_root_limits_reads_writes_and_load` | covered | the Rust test itself, run against the Blood program |
| `curved_step_roundtrips_preserve_topology_and_volume` | covered | the Rust test itself, run against the Blood program |
| `cad_convert_step_to_usda_3mf_and_2d_dxf_section` | covered | the Rust test itself, run against the Blood program |
| `issue_682_step_import_rejects_hostile_bspline_knot_counts` | covered | the Rust test itself, run against the Blood program |

### sculta-cad/tests/cnc_accessibility.rs

| Test | Status | Where or why |
|---|---|---|
| `rfc_013_digest_three_parts_and_six_part_oracle_agreement` | covered | cad/cnc |
| `rfc_013_checks_1_to_5_unchanged_and_non_3axis_preserved` | covered | Blood test: cad/cnc:cnc: the first five checks do not depend on the number of axes |
| `rfc_013_50k_triangle_performance_budget` | n/a | time budget on the Rust build; cad/cnc runs fifty thousand triangles without a limit |

### sculta-cad/tests/iso286_certified.rs

| Test | Status | Where or why |
|---|---|---|
| `issue_811_exact_reproductions_api_and_cli` | covered | the Rust test itself, run against the Blood program |
| `iso286_exhaustive_all_supported_classes_and_boundaries` | covered | the Rust test itself, run against the Blood program |

### sculta-cad/tests/repeatable_results.rs

| Test | Status | Where or why |
|---|---|---|
| `step_colours_are_listed_in_file_order` | covered | Blood test: cad/step/import:step import: colours are listed in the order of the file |
| `workplane_lists_its_faces_in_one_order` | covered | cad/workplane tests |

### sculta-cad/tests/sketch_solver.rs

| Test | Status | Where or why |
|---|---|---|
| `issue_883_mounting_plate_full_under_and_conflicting` | covered | cad/sketch |
| `issue_883_tangent_circles_solve_cleanly` | covered | cad/sketch |

### sculta-cad/tests/step_complex_and_trimmed_nurbs.rs

| Test | Status | Where or why |
|---|---|---|
| `issue_768_complex_rational_bspline_surface_imports_watertight` | covered | cad/step/import tests |
| `issue_769_trimmed_quadratic_bspline_patch_welds_watertight_with_exact_volume` | covered | cad/step/import tests |
| `issue_768_complex_rational_bspline_curve_samples_on_curve` | covered | cad/step/import tests |
| `issue_789_step_export_preserves_nested_group_hierarchy_and_multishell_names` | covered | cad/step/import tests |

### sculta-cad/tests/step_import_regressions.rs

| Test | Status | Where or why |
|---|---|---|
| `issue_866_brep_with_voids_keeps_cavity_and_summary_counts` | covered | cad/step/import tests |
| `issue_867_trimmed_bspline_import_is_deterministic` | covered | cad/step/import tests |
| `issue_874_off_center_through_hole_imports_watertight` | covered | cad/step/import tests |
| `issue_878_surface_of_linear_extrusion_bezier_imports_watertight` | covered | cad/step/import tests |
| `issue_906_color_fanout_dag_completes_instantly` | covered | cad/step/import tests |
| `issue_855_trimmed_sphere_cap_and_windowed_cylinder_import_watertight` | covered | cad/step/import tests |
| `issue_358_analytic_step_seam_free_ref_dir_and_sliver_fallback` | covered | cad/step/import and core/step_brep tests |
| `test_issue_911_step_dedup_and_budgets` | covered | cad/step/import: repeated references count once |

### sculta-cad/tests/step_occt_cylinders.rs

| Test | Status | Where or why |
|---|---|---|
| `occt_plate_with_through_hole_imports_watertight` | covered | cad/step/import tests |
| `occt_standalone_cylinder_with_seam_imports_watertight` | covered | cad/step/import tests |
| `occt_cone_with_seam_to_apex_imports_watertight` | covered | cad/step/import tests |

### sculta-cad/tests/step_trimmed_analytics.rs

| Test | Status | Where or why |
|---|---|---|
| `issue_855_trimmed_sphere_cap_imports_watertight` | covered | cad/step/import tests |
| `issue_855_trimmed_cylinder_with_side_window_imports_watertight` | covered | cad/step/import tests |
| `issue_855_trimmed_cylinder_with_transverse_crosshole_imports_watertight` | covered | cad/step/import tests |

### sculta-cli/src/ledger.rs

| Test | Status | Where or why |
|---|---|---|
| `splits_session_into_five_buckets_and_flags_largest` | covered | Blood test: cli/ledger:ledger splits a session into five buckets and flags the largest |
| `tracks_lint_fix_turns_and_error_taxonomy` | covered | golden scripts recorded from this test (2) |
| `non_strict_or_stale_session_is_not_verified` | covered | golden scripts recorded from this test (1) |

### sculta-cli/tests/cli_boolean_approximate.rs

| Test | Status | Where or why |
|---|---|---|
| `strict_refuses_and_writes_nothing` | n/a | run against Blood: it solves this contact exactly, so nothing is refused |
| `permissive_reports_the_shift` | n/a | run against Blood: it solves this contact exactly, so there is no shift to report |
| `exact_results_carry_no_mark` | covered | the Rust test itself, run against the Blood program |

### sculta-cli/tests/cli_exit_codes.rs

| Test | Status | Where or why |
|---|---|---|
| `blender_python_exception_fails_json_export` | covered | the Rust test itself, run against the Blood program |
| `issue_84_strict_invariant_failure_exits_with_code_3` | covered | the Rust test itself, run against the Blood program |
| `output_write_errors_preserve_earlier_files_and_use_the_requested_format` | covered | the Rust test itself, run against the Blood program |
| `issue_145_closed_stdout_pipe_exits_cleanly_without_panic` | covered | the Rust test itself, run against the Blood program |
| `missing_script_serializes_error_in_json_mode` | covered | the Rust test itself, run against the Blood program |
| `help_gives_the_contact_tolerance_default_each_lint_profile_uses` | covered | the Rust test itself, run against the Blood program |
| `render_and_draw_paths_with_the_wrong_extension_are_rejected` | covered | the Rust test itself, run against the Blood program |
| `preview_options_and_dash_prefixed_scripts` | covered | the Rust test itself, run against the Blood program |
| `issue_757_doctor_reports_env_and_validates_mcp_root` | covered | the Rust test itself, run against the Blood program |

### sculta-cli/tests/cli_export_flags.rs

| Test | Status | Where or why |
|---|---|---|
| `pivot_flag_sets_the_default_and_scripts_can_override_it` | covered | run against Blood: passes but for the version number (0.7.0 against 0.6.0) |
| `invalid_export_flag_values_exit_2` | covered | the Rust test itself, run against the Blood program |
| `issue_393_eval_accepts_repeated_and_comma_separated_out_flags` | covered | the Rust test itself, run against the Blood program |
| `json_output_says_when_only_the_last_part_was_written` | covered | the Rust test itself, run against the Blood program |
| `unsupported_later_format_preserves_existing_output` | covered | the Rust test itself, run against the Blood program |
| `issue_808_cli_export_note_lists_omitted_parts_and_instances` | covered | the Rust test itself, run against the Blood program |
| `issue_849_public_mesh_list_warns_even_when_empty_scene_export_fails` | covered | the Rust test itself, run against the Blood program |

### sculta-cli/tests/cli_fs_guard.rs

| Test | Status | Where or why |
|---|---|---|
| `cli_no_fs_and_allow_import_dir_guard_load` | covered | the Rust test itself, run against the Blood program |

### sculta-cli/tests/cli_same_output_every_run.rs

| Test | Status | Where or why |
|---|---|---|
| `imprint_of_a_solid` | covered | the Rust test itself, run against the Blood program |
| `imprint_of_text` | covered | the Rust test itself, run against the Blood program |
| `hull_of_points` | covered | the Rust test itself, run against the Blood program |
| `join_of_thin_tilted_plates` | covered | the Rust test itself, run against the Blood program |

### sculta-cli/tests/cli_turntable.rs

| Test | Status | Where or why |
|---|---|---|
| `cli_render_turntable_writes_numbered_png_frames` | covered | the Rust test itself, run against the Blood program |

### sculta-cli/tests/convert_cli.rs

| Test | Status | Where or why |
|---|---|---|
| `convert_help_and_usage_errors` | covered | the Rust test itself, run against the Blood program |
| `convert_positional_multi_output_units_axes_and_inspect` | covered | the Rust test itself, run against the Blood program |

### sculta-cli/tests/draw_callouts.rs

| Test | Status | Where or why |
|---|---|---|
| `issue_814_default_svg_bytes_unchanged_and_opt_in_callouts_work` | covered | run against Blood: the SVG has the same segments in another order; core/render/blueprint covers callouts |

### sculta-cli/tests/inspect_glb_parts.rs

| Test | Status | Where or why |
|---|---|---|
| `inspect_checks_each_glb_node_on_its_own` | covered | the Rust test itself, run against the Blood program |

### sculta-cli/tests/inspect_units.rs

| Test | Status | Where or why |
|---|---|---|
| `inspect_reports_geometry_in_the_requested_unit` | covered | the Rust test itself, run against the Blood program |

### sculta-cli/tests/inspect_wt_reason.rs

| Test | Status | Where or why |
|---|---|---|
| `a_wt_bad_line_says_why` | covered | the Rust test itself, run against the Blood program |

### sculta-cli/tests/overlap_hint.rs

| Test | Status | Where or why |
|---|---|---|
| `overlapping_shells_hint_names_options_that_exist` | covered | the Rust test itself, run against the Blood program |

### sculta-cli/tests/scene_materials_cli.rs

| Test | Status | Where or why |
|---|---|---|
| `test_material_srgb_linear_roundtrip_and_translucency_emissive_glb` | covered | the Rust test itself, run against the Blood program |
| `test_non_glb_multi_part_scene_exports` | covered | the Rust test itself, run against the Blood program |
| `test_native_cli_multipart_scene_ergonomics_and_spec` | covered | the Rust test itself, run against the Blood program |

### sculta-cli/tests/subcommand_help.rs

| Test | Status | Where or why |
|---|---|---|
| `the_full_help_is_the_same_however_it_is_asked_for` | covered | the Rust test itself, run against the Blood program |
| `each_command_explains_its_own_options` | covered | the Rust test itself, run against the Blood program |
| `version_flags_print_the_version_even_next_to_help` | covered | the Rust test itself, run against the Blood program |
| `unknown_commands_and_topics_are_usage_errors` | covered | the Rust test itself, run against the Blood program |

### sculta-cli/tests/token_ledger_cli.rs

| Test | Status | Where or why |
|---|---|---|
| `ledger_cli_splits_real_mcp_journal_into_five_buckets` | covered | the Rust test itself, run against the Blood program |
| `print_and_cad_mcp_servers_write_ledger_compatible_logs` | covered | the Rust test itself, run against the Blood program |
| `spec_limits_topic_and_spec_pipe_document_limits` | covered | the Rust test itself, run against the Blood program |

### sculta-core/src/analytic.rs

| Test | Status | Where or why |
|---|---|---|
| `cylinder_and_plane_snap_3_surfaces_exact` | covered | core/analytic |
| `equal_radius_orthogonal_cylinders_project_smoothly_at_saddle` | covered | core/analytic |
| `cone_signed_distance_and_normal_match_iso_step_convention` | covered | core/analytic |

### sculta-core/src/bevel_pro.rs

| Test | Status | Where or why |
|---|---|---|
| `profile_lies_on_its_curve_and_is_symmetric` | covered | Blood test: core/bevel_pro/profile:a profile lies on its curve and is symmetric |
| `profile_special_cases` | covered | Blood test: core/bevel_pro/profile:profile special cases |

### sculta-core/src/boolean.rs

| Test | Status | Where or why |
|---|---|---|
| `ray_triangle_preserves_miss_and_graze_boundaries` | n/a | checks an internal function of the Rust boolean kernel (SIMD, buckets, scratch reuse, fast against general path). The Blood kernel has other internals; core/boolean tests and golden scripts check its results |
| `paired_ray_bounds_match_scalar_at_slab_boundaries` | n/a | checks an internal function of the Rust boolean kernel (SIMD, buckets, scratch reuse, fast against general path). The Blood kernel has other internals; core/boolean tests and golden scripts check its results |
| `partial_parity_retries_grazing_rays_before_requesting_the_full_solid` | n/a | checks an internal function of the Rust boolean kernel (SIMD, buckets, scratch reuse, fast against general path). The Blood kernel has other internals; core/boolean tests and golden scripts check its results |
| `triangle_projections_match_scalar_dot_bits` | n/a | checks an internal function of the Rust boolean kernel (SIMD, buckets, scratch reuse, fast against general path). The Blood kernel has other internals; core/boolean tests and golden scripts check its results |
| `cylinder_fans_skip_only_queries_that_cannot_change_the_verdict` | n/a | checks an internal function of the Rust boolean kernel (SIMD, buckets, scratch reuse, fast against general path). The Blood kernel has other internals; core/boolean tests and golden scripts check its results |
| `earlier_faces_can_still_intersect_a_trailing_fan` | n/a | checks an internal function of the Rust boolean kernel (SIMD, buckets, scratch reuse, fast against general path). The Blood kernel has other internals; core/boolean tests and golden scripts check its results |
| `si_bounds_include_the_padding_on_every_axis` | n/a | padding of an internal Rust box test; core/bvh4 box queries match a full scan |
| `disjoint_triangles_in_a_shared_leaf_still_count_toward_the_budget` | n/a | checks an internal function of the Rust boolean kernel (SIMD, buckets, scratch reuse, fast against general path). The Blood kernel has other internals; core/boolean tests and golden scripts check its results |
| `coincident_indices_preserve_exact_positions_even_on_hash_collisions` | n/a | checks an internal function of the Rust boolean kernel (SIMD, buckets, scratch reuse, fast against general path). The Blood kernel has other internals; core/boolean tests and golden scripts check its results |
| `face_signatures_rotate_triangles_only_and_keep_the_first_minimum` | n/a | checks an internal function of the Rust boolean kernel (SIMD, buckets, scratch reuse, fast against general path). The Blood kernel has other internals; core/boolean tests and golden scripts check its results |
| `incremental_certification_checks_the_full_extent_of_new_faces` | n/a | checks an internal function of the Rust boolean kernel (SIMD, buckets, scratch reuse, fast against general path). The Blood kernel has other internals; core/boolean tests and golden scripts check its results |
| `incremental_certification_checks_crossings_across_mask_words` | n/a | checks an internal function of the Rust boolean kernel (SIMD, buckets, scratch reuse, fast against general path). The Blood kernel has other internals; core/boolean tests and golden scripts check its results |
| `incidence_masks_only_remove_the_shared_triangle_bits` | n/a | checks an internal function of the Rust boolean kernel (SIMD, buckets, scratch reuse, fast against general path). The Blood kernel has other internals; core/boolean tests and golden scripts check its results |
| `self_intersection_skips_shared_indices_in_every_corner_pair` | covered | core/boolean/soundness |
| `self_intersection_excludes_unwelded_neighbors_at_the_position_tolerance` | covered | core/boolean/soundness |
| `triangle_overlap_distinguishes_a_small_gap_from_a_crossing` | covered | core/boolean/soundness |
| `plane_separation_preserves_strict_comparisons_for_nonfinite_distances` | n/a | checks an internal function of the Rust boolean kernel (SIMD, buckets, scratch reuse, fast against general path). The Blood kernel has other internals; core/boolean tests and golden scripts check its results |
| `plane_crossings_match_general_scan_at_tolerance_and_ties` | n/a | checks an internal function of the Rust boolean kernel (SIMD, buckets, scratch reuse, fast against general path). The Blood kernel has other internals; core/boolean tests and golden scripts check its results |
| `arrangement_distinguishes_disjoint_touching_short_and_overlapping_intervals` | n/a | checks an internal function of the Rust boolean kernel (SIMD, buckets, scratch reuse, fast against general path). The Blood kernel has other internals; core/boolean tests and golden scripts check its results |
| `arrangement_welds_to_the_first_endpoint_within_tolerance` | n/a | checks an internal function of the Rust boolean kernel (SIMD, buckets, scratch reuse, fast against general path). The Blood kernel has other internals; core/boolean tests and golden scripts check its results |
| `edge_grading_preserves_the_split_threshold_and_clears_old_points` | n/a | checks an internal function of the Rust boolean kernel (SIMD, buckets, scratch reuse, fast against general path). The Blood kernel has other internals; core/boolean tests and golden scripts check its results |
| `arrangement_rechecks_interior_degree_after_boundary_only_cuts` | n/a | checks an internal function of the Rust boolean kernel (SIMD, buckets, scratch reuse, fast against general path). The Blood kernel has other internals; core/boolean tests and golden scripts check its results |
| `arrangement_uses_first_largest_triangle_per_region` | n/a | checks an internal function of the Rust boolean kernel (SIMD, buckets, scratch reuse, fast against general path). The Blood kernel has other internals; core/boolean tests and golden scripts check its results |
| `arrangement_preserves_boundary_order_after_a_failed_split` | n/a | checks an internal function of the Rust boolean kernel (SIMD, buckets, scratch reuse, fast against general path). The Blood kernel has other internals; core/boolean tests and golden scripts check its results |
| `coplanar_collapse_preserves_face_order_across_inline_capacity` | n/a | checks an internal function of the Rust boolean kernel (SIMD, buckets, scratch reuse, fast against general path). The Blood kernel has other internals; core/boolean tests and golden scripts check its results |
| `assembly_restores_inline_and_spilled_tags_in_order` | n/a | checks an internal function of the Rust boolean kernel (SIMD, buckets, scratch reuse, fast against general path). The Blood kernel has other internals; core/boolean tests and golden scripts check its results |
| `failed_assembly_simplification_restores_geometry_and_provenance` | n/a | checks an internal function of the Rust boolean kernel (SIMD, buckets, scratch reuse, fast against general path). The Blood kernel has other internals; core/boolean tests and golden scripts check its results |
| `cached_edges_match_full_winding_check` | n/a | checks an internal function of the Rust boolean kernel (SIMD, buckets, scratch reuse, fast against general path). The Blood kernel has other internals; core/boolean tests and golden scripts check its results |
| `triangle_entry_preserves_source_and_winding_for_all_permutations` | n/a | checks an internal function of the Rust boolean kernel (SIMD, buckets, scratch reuse, fast against general path). The Blood kernel has other internals; core/boolean tests and golden scripts check its results |
| `assembly_compacts_before_cancellation_and_keeps_first_source` | n/a | checks an internal function of the Rust boolean kernel (SIMD, buckets, scratch reuse, fast against general path). The Blood kernel has other internals; core/boolean tests and golden scripts check its results |
| `assembly_accepts_three_distinct_positions_per_triangle` | n/a | checks an internal function of the Rust boolean kernel (SIMD, buckets, scratch reuse, fast against general path). The Blood kernel has other internals; core/boolean tests and golden scripts check its results |
| `directed_corner_keeps_full_index_and_sort_order` | n/a | checks an internal function of the Rust boolean kernel (SIMD, buckets, scratch reuse, fast against general path). The Blood kernel has other internals; core/boolean tests and golden scripts check its results |
| `triangle_edges_keep_corner_order_for_repeated_and_reversed_edges` | n/a | checks an internal function of the Rust boolean kernel (SIMD, buckets, scratch reuse, fast against general path). The Blood kernel has other internals; core/boolean tests and golden scripts check its results |
| `triangle_sort_reuses_scratch_across_sizes_without_stale_edges` | n/a | checks an internal function of the Rust boolean kernel (SIMD, buckets, scratch reuse, fast against general path). The Blood kernel has other internals; core/boolean tests and golden scripts check its results |
| `triangle_fans_split_in_corner_order_and_keep_seam_vertices_shared` | n/a | checks an internal function of the Rust boolean kernel (SIMD, buckets, scratch reuse, fast against general path). The Blood kernel has other internals; core/boolean tests and golden scripts check its results |
| `split_reuses_only_unchanged_triangle_edges` | n/a | checks an internal function of the Rust boolean kernel (SIMD, buckets, scratch reuse, fast against general path). The Blood kernel has other internals; core/boolean tests and golden scripts check its results |
| `split_edge_counts_match_full_check_with_winding_and_seams` | n/a | checks an internal function of the Rust boolean kernel (SIMD, buckets, scratch reuse, fast against general path). The Blood kernel has other internals; core/boolean tests and golden scripts check its results |
| `vertex_buckets_match_total_order_for_dense_and_sparse_records` | n/a | checks an internal function of the Rust boolean kernel (SIMD, buckets, scratch reuse, fast against general path). The Blood kernel has other internals; core/boolean tests and golden scripts check its results |
| `nudge_scopes_are_isolated_and_displacements_are_measured_in_model_units` | n/a | nudge bookkeeping; core/boolean/nudge covers what a caller sees |
| `point_in_tri_tolerance_is_a_distance_even_past_a_short_edge` | n/a | tolerance of an internal Rust predicate; the Blood kernel uses exact predicates |
| `local_and_global_booleans_give_the_same_vertex_colors` | covered | core/ops/vcolor: booleans interpolate the colours of split faces |
| `actionable_bad_edge_pair_and_self_intersection_diagnostics` | covered | golden scripts recorded from this test (2) |
| `open_imported_surface_gets_a_solidify_hint_not_a_cutter_hint` | covered | Blood test: core/boolean/diagnosis:an open imported surface gets a solidify hint, not a cutter hint |
| `pinched_vertex_count_tris_matches_general_path` | n/a | checks an internal function of the Rust boolean kernel (SIMD, buckets, scratch reuse, fast against general path). The Blood kernel has other internals; core/boolean tests and golden scripts check its results |
| `emit_uncancelled_bucket_sort_matches_reference_order_and_cancellation` | n/a | checks an internal function of the Rust boolean kernel (SIMD, buckets, scratch reuse, fast against general path). The Blood kernel has other internals; core/boolean tests and golden scripts check its results |
| `simplify_coplanar_fast_skip_curved_shell` | n/a | internal simplification pass; core/boolean tests check the closed result |
| `assemble_triangles_grows_intern_table_for_disconnected_soup` | n/a | checks an internal function of the Rust boolean kernel (SIMD, buckets, scratch reuse, fast against general path). The Blood kernel has other internals; core/boolean tests and golden scripts check its results |
| `csg_worker_handles_concurrent_calls_and_panic_propagation` | n/a | Rust thread pool |
| `sort_by_vertex_small_buckets_match_std_sort` | n/a | checks an internal function of the Rust boolean kernel (SIMD, buckets, scratch reuse, fast against general path). The Blood kernel has other internals; core/boolean tests and golden scripts check its results |
| `extract_tris_fast_paths_on_quad_sphere` | n/a | checks an internal function of the Rust boolean kernel (SIMD, buckets, scratch reuse, fast against general path). The Blood kernel has other internals; core/boolean tests and golden scripts check its results |
| `certify_from_operand_old_bb_and_tri_filter_preserve_classification` | n/a | checks an internal function of the Rust boolean kernel (SIMD, buckets, scratch reuse, fast against general path). The Blood kernel has other internals; core/boolean tests and golden scripts check its results |
| `simplify_assembled_mesh_delaunay_preserves_manifoldness` | n/a | internal simplification pass; core/boolean tests check the closed result |
| `small_si_clear_word_tiers_and_lazy_old_tri_detect_clear_and_overlap` | n/a | checks an internal function of the Rust boolean kernel (SIMD, buckets, scratch reuse, fast against general path). The Blood kernel has other internals; core/boolean tests and golden scripts check its results |
| `tris_overlap_3d_unnormalized_line_dir_and_nan_match_exact_boundaries` | n/a | checks an internal function of the Rust boolean kernel (SIMD, buckets, scratch reuse, fast against general path). The Blood kernel has other internals; core/boolean tests and golden scripts check its results |
| `ray_tri_intersect_deferred_div_matches_exact_boundaries` | n/a | checks an internal function of the Rust boolean kernel (SIMD, buckets, scratch reuse, fast against general path). The Blood kernel has other internals; core/boolean tests and golden scripts check its results |
| `connected_component_aabbs_matches_face_groups_and_cleans_scratch` | n/a | checks an internal function of the Rust boolean kernel (SIMD, buckets, scratch reuse, fast against general path). The Blood kernel has other internals; core/boolean tests and golden scripts check its results |
| `csg_worker_join_chunks4_and_join_sides_preserve_exact_order` | n/a | checks an internal function of the Rust boolean kernel (SIMD, buckets, scratch reuse, fast against general path). The Blood kernel has other internals; core/boolean tests and golden scripts check its results |
| `unfold_and_flip_sqrt_free_guards_preserve_exact_semantics` | n/a | checks an internal function of the Rust boolean kernel (SIMD, buckets, scratch reuse, fast against general path). The Blood kernel has other internals; core/boolean tests and golden scripts check its results |
| `frozen_hash_tables_and_flip_scratch_reuse_match_exact_semantics` | n/a | checks an internal function of the Rust boolean kernel (SIMD, buckets, scratch reuse, fast against general path). The Blood kernel has other internals; core/boolean tests and golden scripts check its results |
| `batch_multi_hole_cut_poly_slot_pool_and_bvh4_point_t_junctions_are_watertight` | covered | core/boolean/diagnosis: a batch of 24 holes in one tool is watertight |
| `budgeted_self_overlap_arr_overflow_and_cancel_tris_paths` | n/a | checks an internal function of the Rust boolean kernel (SIMD, buckets, scratch reuse, fast against general path). The Blood kernel has other internals; core/boolean tests and golden scripts check its results |
| `parallel_t_junction_and_coplanar_interval_envelope_exactness` | n/a | checks an internal function of the Rust boolean kernel (SIMD, buckets, scratch reuse, fast against general path). The Blood kernel has other internals; core/boolean tests and golden scripts check its results |
| `simplify_coplanar_reordered_check_preserves_manifold` | n/a | internal simplification pass; core/boolean tests check the closed result |
| `point_bvh_query_aabb_excluding_omits_triangle_corners_and_keeps_interior_hits` | n/a | checks an internal function of the Rust boolean kernel (SIMD, buckets, scratch reuse, fast against general path). The Blood kernel has other internals; core/boolean tests and golden scripts check its results |
| `delaunay_lazy_edge_set_and_overlap_early_rejects_match_exact_results` | n/a | checks an internal function of the Rust boolean kernel (SIMD, buckets, scratch reuse, fast against general path). The Blood kernel has other internals; core/boolean tests and golden scripts check its results |
| `self_intersection_parallel_quad_pass_and_sorted_undirected_edges_match_reference` | n/a | checks an internal function of the Rust boolean kernel (SIMD, buckets, scratch reuse, fast against general path). The Blood kernel has other internals; core/boolean tests and golden scripts check its results |

### sculta-core/src/bvh4.rs

| Test | Status | Where or why |
|---|---|---|
| `outward_rounding_is_tight_at_float_boundaries` | covered | core/bvh4 tests |
| `overlap_and_ray_preserve_leaf_order_for_every_internal_hit_mask` | n/a | SIMD lane order, thread builds or bit tricks of the Rust BVH |
| `ray_resumes_pending_sibling_after_single_child_descent` | n/a | SIMD lane order, thread builds or bit tricks of the Rust BVH |
| `mixed_ray_lanes_preserve_leaf_order_and_early_exit` | n/a | SIMD lane order, thread builds or bit tricks of the Rust BVH |
| `median_on_each_axis_orders_signed_zero_then_primitive_index` | n/a | SIMD lane order, thread builds or bit tricks of the Rust BVH |
| `tied_centers_visit_each_primitive_once_even_when_every_lane_hits` | n/a | SIMD lane order, thread builds or bit tricks of the Rust BVH |
| `outward_f32_rounding_encloses_exact_f64_across_scales` | covered | core/bvh4 tests |
| `bvh4_overlap_and_closest_match_brute_force` | covered | core/bvh4 tests |
| `f64_to_ord_u64_matches_total_cmp` | n/a | SIMD lane order, thread builds or bit tricks of the Rust BVH |
| `bvh4_self_overlap_matches_brute_force_with_no_duplicates` | covered | core/bvh4 tests |
| `f32_next_up_bits_and_pad_conservative` | n/a | SIMD lane order, thread builds or bit tricks of the Rust BVH |
| `build_handles_small_and_exact_leaf_counts` | covered | core/bvh4 tests |
| `build_parallel_and_self_overlap_parallel_match_sequential` | n/a | SIMD lane order, thread builds or bit tricks of the Rust BVH |
| `partition_2way_small_large_and_tied_keys_match_select_nth` | n/a | SIMD lane order, thread builds or bit tricks of the Rust BVH |
| `partition_2way32_networks_and_quickselect_match_select_nth` | n/a | SIMD lane order, thread builds or bit tricks of the Rust BVH |
| `f32_ord_roundtrip_and_build_parallel_f32_match_sequential` | n/a | SIMD lane order, thread builds or bit tricks of the Rust BVH |
| `simd_pad_eps_fast_self_overlap_covers_every_exact_pair_and_fallback` | n/a | SIMD lane order, thread builds or bit tricks of the Rust BVH |
| `item32_bounds_matches_scalar_across_lengths_and_extremes` | n/a | SIMD lane order, thread builds or bit tricks of the Rust BVH |
| `traverse_pos_ray_inv32_matches_traverse_pos_ray_exact` | n/a | SIMD lane order, thread builds or bit tricks of the Rust BVH |

### sculta-core/src/cdt.rs

| Test | Status | Where or why |
|---|---|---|
| `edge_classification_matches_signed_distance_at_tolerance_and_extreme_scales` | covered | core/cdt tests |
| `slot_lookup_preserves_first_match_and_missing_neighbors` | n/a | internal slot lookup and SIMD remainders |
| `constraints_split_at_collinear_vertices_in_groups_and_tail` | covered | core/cdt tests |
| `neighbour_slots_follow_flips_and_fixed_edge_splits` | covered | core/cdt tests |
| `legalization_respects_a_fixed_diagonal_and_checks_both_sides` | covered | core/cdt tests |
| `insertion_distinguishes_corners_edges_and_interior` | covered | Blood test: core/cdt:insertion distinguishes corners, edges and the inside |
| `constrain_with_queue_simd_matches_across_group_remainders` | n/a | internal slot lookup and SIMD remainders |

### sculta-core/src/codecs.rs

| Test | Status | Where or why |
|---|---|---|
| `base64_round_trip_various_lengths` | covered | core/codecs, core/convert/fuzz (zip) |
| `inflate_stored_fixed_and_dynamic_blocks` | covered | core/codecs, core/convert/fuzz (zip) |
| `zip_reader_handles_stored_and_deflated_entries` | covered | core/codecs, core/convert/fuzz (zip) |
| `inflate_zlib_verifies_header_and_adler32_and_aligned_zip_handles_all_remainders` | covered | core/codecs, core/convert/fuzz (zip) |

### sculta-core/src/curves.rs

| Test | Status | Where or why |
|---|---|---|
| `tapered_tube_path_drops_repeats_and_detects_loops` | covered | Blood test: core/curves/curves:tapered tube path drops repeats and detects loops |
| `sorted_hole_bridge_and_stack_nurbs_preserve_exact_geometry` | covered | Blood test: core/scene/modeling:scene modeling: a negative extrude pushes any side in, zero and too mu |

### sculta-core/src/export.rs

| Test | Status | Where or why |
|---|---|---|
| `scene_glb_cache_does_not_pin_sources_or_block_concurrent_exports` | n/a | Rust export cache and threads |
| `plain_and_general_glb_packing_agree_bit_for_bit` | n/a | Rust GLB packing fast paths; lang/glb and core/export tests check the bytes written |
| `push_usize_matches_display` | n/a | integer formatting of the Rust exporter |
| `push_fixed6_matches_rust_fmt_exact` | covered | core/export: fixed-point fast path matches exact formatting, push_coord writes what fmt_coord gives |
| `push_xml_escaped_attr_handles_specials_and_utf8` | covered | core/render/blueprint: titles are escaped |
| `push_fixed8_matches_rust_fmt_exact` | covered | core/export: fixed-point fast path matches exact formatting, push_coord writes what fmt_coord gives |
| `push_usize_str_matches_rust_fmt_exact` | n/a | integer formatting of the Rust exporter |
| `push_fixed2_matches_rust_fmt_exact` | covered | core/export: fixed-point fast path matches exact formatting, push_coord writes what fmt_coord gives |
| `glb_bulk_le_pack_matches_scalar_bytes` | n/a | Rust GLB packing fast paths; lang/glb and core/export tests check the bytes written |
| `direct_glb_chunked_3mf_and_parallel_step_edge_cases` | covered | core/export, core/step_brep, golden scripts |
| `push_fixed10_str_matches_std_format_across_edges_and_random` | covered | core/export: fixed-point fast path matches exact formatting, push_coord writes what fmt_coord gives |
| `glb_weld_keeps_triangles_thinner_than_a_micrometer` | gap | a triangle under one micrometre keeps its place in GLB: no Blood test |
| `plain_single_material_glb_pack_handles_tris_quads_and_non_unit_normals` | covered | Blood test: core/render/blueprint:bore and bolt circle callouts are opt-in |
| `glb_pack_scratch_generation_reuse_and_u16_narrowing_match_reference` | n/a | Rust GLB packing fast paths; lang/glb and core/export tests check the bytes written |

### sculta-core/src/export_opts.rs

| Test | Status | Where or why |
|---|---|---|
| `issue_394_named_glb_for_blend_keeps_part_name` | covered | Blood test: core/export/export:a single part keeps the given name |

### sculta-core/src/fasthash.rs

| Test | Status | Where or why |
|---|---|---|
| `grid_cells_spread_over_buckets` | n/a | Rust hash containers; Blood uses std.Map |
| `bytes_split_into_little_endian_words` | covered | Blood test: core/fasthash:bytes split into little endian words |
| `containers_behave_like_the_standard_ones` | n/a | Rust hash containers; Blood uses std.Map |

### sculta-core/src/features.rs

| Test | Status | Where or why |
|---|---|---|
| `bvh_symmetry_wall_thickness_and_cylinder_reject_cache_are_exact` | covered | core/features |

### sculta-core/src/fs_roots.rs

| Test | Status | Where or why |
|---|---|---|
| `mcp_root_args_reject_unknown_flags` | covered | Blood test: core/fs_roots:fs_roots: --mcp accepts only root arguments |
| `roots_fail_closed` | covered | core/fs_roots |

### sculta-core/src/import.rs

| Test | Status | Where or why |
|---|---|---|
| `pos_weld_table_growth_clear_and_neg_zero` | covered | core/import |
| `outward_winding_check_flips_closed_inverted_and_preserves_open_shell` | covered | core/import |

### sculta-core/src/instancing.rs

| Test | Status | Where or why |
|---|---|---|
| `trs_exact_recovery_for_translation_rotation_and_nonuniform_scale` | gap | instance detection statistics and the choice of pack strategy: exports are covered, the counters are not |
| `trs_dedup_rejects_reflected_or_different_topology_safely` | gap | instance detection statistics and the choice of pack strategy: exports are covered, the counters are not |
| `int4_scene_pack_policy_routes_all_four_regimes_deterministically` | gap | instance detection statistics and the choice of pack strategy: exports are covered, the counters are not |

### sculta-core/src/invariants.rs

| Test | Status | Where or why |
|---|---|---|
| `certified_components_ignore_unused_vertices_and_merge_late_connections` | n/a | a fast path of the Rust invariants compared with the general one |
| `repeated_triangle_index_forces_full_validation` | gap | a face that repeats an index reports not watertight: covered in part by core/invariants |
| `tag_counts_merge_shared_and_separate_allocations_across_cache_limit` | n/a | tag histogram cache |
| `check_manifold_closure_matches_compute` | n/a | a fast path of the Rust invariants compared with the general one |
| `summary_line_fast_formatter_matches_std_format_exact` | n/a | summary line fast formatter; core/invariants checks the line |
| `algebraic_quad_volume_and_fused_certified_dsu_match_uncertified` | n/a | a fast path of the Rust invariants compared with the general one |
| `planar_ngon_fast_path_matches_blueprint_and_analytic_volume` | n/a | a fast path of the Rust invariants compared with the general one |
| `signed_display_volume_and_compactness_match_reference` | covered | core/invariants: display volumes print like the reference |

### sculta-core/src/mesh/weld_tests.rs

| Test | Status | Where or why |
|---|---|---|
| `weld_order_matches_total_cmp_at_sign_and_payload_boundaries` | n/a | index activation and fast paths of the Rust weld; the Blood weld is checked by core/mesh_weld |
| `latest_representative_wins_not_nearest` | covered | Blood test: core/mesh_weld:latest representative wins and merged points do not chain |
| `merged_points_do_not_extend_tolerance_chains` | covered | core/mesh_weld |
| `all_nine_neighbor_cells_preserve_candidates` | covered | core/mesh_weld |
| `y_search_does_not_skip_matches_across_overlapping_x_groups` | covered | core/mesh_weld |
| `isolated_plane_respects_underflow_in_squared_distance` | covered | core/mesh_weld |
| `rounded_distance_and_next_bit_boundaries` | covered | core/mesh_weld |
| `signed_zero_and_nan_payloads_keep_representative_bits` | covered | core/mesh_weld |
| `exceptional_tolerances_and_coordinates_match_old_sweep` | covered | Blood test: core/mesh_weld:exceptional tolerances and coordinates match the old sweep |
| `safe_quotient_limits_and_normal_tolerance_scales` | covered | core/mesh_weld |
| `fixed_seed_plane_slab_volume_clusters_and_duplicates` | covered | core/mesh_weld |
| `cleanup_keeps_corner_attributes_aligned_after_multiple_collapses` | covered | core/mesh_weld |
| `cleanup_keeps_actual_corner_attributes_and_mesh_metadata` | covered | core/mesh_weld |
| `moderate_or_cheap_searches_do_not_pay_for_an_index` | n/a | index activation and fast paths of the Rust weld; the Blood weld is checked by core/mesh_weld |
| `long_x_separated_searches_never_activate_the_index` | n/a | index activation and fast paths of the Rust weld; the Blood weld is checked by core/mesh_weld |
| `index_unsafe_domain_keeps_the_full_legacy_scan` | n/a | index activation and fast paths of the Rust weld; the Blood weld is checked by core/mesh_weld |
| `a_long_unsuccessful_search_activates_the_index_once` | n/a | index activation and fast paths of the Rust weld; the Blood weld is checked by core/mesh_weld |
| `activated_index_uses_seeded_and_new_representatives` | n/a | index activation and fast paths of the Rust weld; the Blood weld is checked by core/mesh_weld |
| `per_cell_x_break_and_emitted_x_window_keep_older_representatives_out` | n/a | index activation and fast paths of the Rust weld; the Blood weld is checked by core/mesh_weld |
| `unsafe_domain_is_validated_once_including_future_points` | n/a | index activation and fast paths of the Rust weld; the Blood weld is checked by core/mesh_weld |
| `numerical_fixtures_really_use_the_index_when_safe` | n/a | index activation and fast paths of the Rust weld; the Blood weld is checked by core/mesh_weld |
| `empty_input_preserves_early_return` | covered | core/mesh_weld |

### sculta-core/src/mesh.rs

| Test | Status | Where or why |
|---|---|---|
| `cap_fan_preserves_corner_order_through_the_last_triangle` | covered | core/mesh_tri, core/mesh_ops |
| `concave_polygon_resumes_clipping_after_the_first_ear` | covered | core/mesh_tri, core/mesh_ops |
| `triangulate_face_quad_concave_and_degenerate_match_normal_sign` | covered | core/mesh_tri, core/mesh_ops |
| `geometry_fingerprint_four_lane_detects_vertex_face_and_winding_edits` | covered | core/mesh_tri: fingerprint sees edits |
| `ensure_outward_winding_handles_inverted_warped_quads_and_shared_tags` | covered | core/mesh_tri, core/mesh_ops |
| `planar_ngon_outward_winding_and_translate_certificates` | covered | core/mesh_tri, core/mesh_ops |
| `corner_normals_half_angle_and_quad_fast_paths_are_unit_and_consistent` | n/a | fast paths and interning of the Rust mesh type |
| `weld_remap_linear_bucket_and_triangle_fast_path_exactness` | n/a | index activation and fast paths of the Rust weld; the Blood weld is checked by core/mesh_weld |
| `triangulate_face_corners_convex_cap_and_nonconvex_fallback` | n/a | fast paths and interning of the Rust mesh type |
| `tag_interning_and_histogram_last_ptr_cache_exact` | n/a | fast paths and interning of the Rust mesh type |
| `static_tag_variants_ord_hash_serde_and_sphere_histogram` | covered | core/mesh, core/mesh_ops: tags and shading |
| `lazy_corner_normals_handles_flat_smooth_bevel_and_unweighted` | covered | core/mesh, core/mesh_ops: tags and shading |
| `eight_lane_fingerprint_static_tag_histogram_and_packed_tri_flood_fill` | n/a | fast paths and interning of the Rust mesh type |
| `corner_normals_right_angle_acos_and_lazy_bevel_degen_paths_are_exact` | n/a | fast paths and interning of the Rust mesh type |
| `quad_triangulation_fast_path_matches_exact_newell_across_convex_concave_and_degen` | n/a | fast paths and interning of the Rust mesh type |

### sculta-core/src/op_cache.rs

| Test | Status | Where or why |
|---|---|---|
| `a_hit_equals_a_real_run_in_the_current_numbering` | covered | core/op_cache |
| `a_hit_after_undo_accounts_for_ids_above_the_counter` | covered | Blood test: core/op_cache:op cache: a hit after undo accounts for ids above the counter |
| `keys_follow_id_order_and_sharing_but_not_values` | covered | core/op_cache |
| `undescribable_inputs_have_no_key` | covered | core/op_cache |
| `results_with_warnings_or_foreign_ids_are_not_kept` | covered | Blood test: core/op_cache:op cache: results with warnings or foreign ids are not kept |
| `the_least_recently_used_operation_goes_first` | covered | core/op_cache |
| `repeated_parts_and_contacts_match_an_uncached_scene` | covered | core/op_cache |

### sculta-core/src/ops.rs

| Test | Status | Where or why |
|---|---|---|
| `subsurf_extrude_bevel_selector_invariants` | covered | core/ops and core/scene/modeling tests |
| `p22_shell_inset_sweep_and_bevel_preserve_watertightness` | covered | core/ops and core/scene/modeling tests |
| `subsurf_flat_quad_steps_and_decimate_collapse_meta_preserve_invariants` | covered | core/ops and core/scene/modeling tests |
| `bevel_general_polyhedron_compact_csr_and_tri_guard_preserve_watertightness` | covered | core/ops and core/scene/modeling tests |

### sculta-core/src/primitives.rs

| Test | Status | Where or why |
|---|---|---|
| `cached_trig_tables_are_bit_identical_to_direct_sin_cos` | n/a | cached trigonometry table of the Rust primitives |

### sculta-core/src/remesh.rs

| Test | Status | Where or why |
|---|---|---|
| `remesh_voxel_smallvec_scanlines_and_sliding_mask_preserve_manifoldness` | covered | core/remesh |

### sculta-core/src/render/blend.rs

| Test | Status | Where or why |
|---|---|---|
| `patch_order_respects_connectivity_material_and_creases` | covered | core/render/render: translucent patches |

### sculta-core/src/render/camera.rs

| Test | Status | Where or why |
|---|---|---|
| `clip_keeps_face_local_rgba_on_a_shared_edge` | covered | core/render/camera |

### sculta-core/src/render/checksum.rs

| Test | Status | Where or why |
|---|---|---|
| `adler_matches_bytewise_updates_across_rows_and_block_boundaries` | n/a | SIMD, checksum and reuse paths of the Rust renderer; core/render decodes the PNG back to pixels |
| `png_crc_includes_tag_and_all_tail_bytes` | n/a | SIMD, checksum and reuse paths of the Rust renderer; core/render decodes the PNG back to pixels |
| `crc32_bytes_matches_bitwise_ieee` | n/a | SIMD, checksum and reuse paths of the Rust renderer; core/render decodes the PNG back to pixels |

### sculta-core/src/render.rs

| Test | Status | Where or why |
|---|---|---|
| `spans_match_wide_arithmetic` | n/a | SIMD, checksum and reuse paths of the Rust renderer; core/render decodes the PNG back to pixels |
| `shared_diagonal_is_covered_once` | covered | core/render tests |
| `screen_plan_matches_wide_coverage_on_randomized_and_horizontal_triangles` | n/a | SIMD, checksum and reuse paths of the Rust renderer; core/render decodes the PNG back to pixels |
| `lazy_shading_and_hiz_skip_occluded_and_subpixel_triangles` | n/a | SIMD, checksum and reuse paths of the Rust renderer; core/render decodes the PNG back to pixels |
| `opaque_wall_hides_edges_even_with_an_offscreen_box_at_the_eye` | covered | core/render tests |
| `rectangular_camera_uses_vertical_span_or_vertical_fov` | covered | core/render tests |
| `coplanar_translucent_faces_blend_in_one_order_across_their_overlap` | covered | core/render tests |
| `perspective_keeps_the_nearer_rail_in_front_of_a_wall` | covered | core/render tests |
| `free_camera_clips_geometry_behind_the_eye` | covered | Blood test: core/render/camera:a free camera clips geometry behind the eye |
| `perspective_paint_midpoint_stays_on_the_surface` | covered | core/render tests |
| `vertex_colors_blend_across_a_face` | covered | core/render tests |
| `iso_places_the_positive_x_marker_on_the_right` | covered | core/render/render: the isometric view has plus X on the right |
| `translucent_diagonal_is_blended_exactly_once_in_either_winding` | covered | core/render tests |
| `triangles_that_share_an_edge_leave_no_hole_between_them` | covered | core/render tests |
| `label_characters_are_all_distinct` | covered | Blood test: core/render/render:label characters are all distinct and stay in their cell |
| `png_preserves_filter_matches_and_short_zero_run_tails` | covered | core/render tests |
| `transparent_reset_and_simd_png_have_no_stale_background_leakage` | n/a | SIMD, checksum and reuse paths of the Rust renderer; core/render decodes the PNG back to pixels |
| `dirty_rect_reset_and_clean_row_png_skip_are_byte_identical` | n/a | SIMD, checksum and reuse paths of the Rust renderer; core/render decodes the PNG back to pixels |
| `triple_literal_deflate_matches_scalar_reference` | n/a | SIMD, checksum and reuse paths of the Rust renderer; core/render decodes the PNG back to pixels |
| `simd_ssao_matches_scalar_reference_bit_for_bit` | n/a | SIMD, checksum and reuse paths of the Rust renderer; core/render decodes the PNG back to pixels |
| `quad_panels_swap_only_when_edge_on` | covered | Blood test: core/render/render:quad panels swap only when edge-on |
| `parallel_quad_matches_sequential_byte_for_byte` | covered | core/render: pictures repeat byte for byte |
| `bucketed_edge_runs_match_sort_order_and_multiplicity` | n/a | SIMD, checksum and reuse paths of the Rust renderer; core/render decodes the PNG back to pixels |
| `blueprint_single_pass_matches_invariants_and_draws_silhouettes` | covered | core/render/blueprint |
| `small_tri_halfspace_and_steep_stepper_match_wide_reference` | n/a | SIMD, checksum and reuse paths of the Rust renderer; core/render decodes the PNG back to pixels |
| `flat_shading_matches_smooth_key_light_falloff_on_away_faces` | covered | core/render: flat faces away from the key light |
| `pbr_metallic_and_roughness_differentiate_materials` | covered | core/render: metal and matte differ |

### sculta-core/src/scene/preview.rs

| Test | Status | Where or why |
|---|---|---|
| `local_projections_survive_reframing_and_quad_camera_swaps` | n/a | projection cache of the Rust preview; Blood draws each picture anew |
| `projection_budget_reserves_all_nine_views` | n/a | projection cache of the Rust preview; Blood draws each picture anew |
| `command_reuse_survives_reindexing_but_tracks_implicit_color` | n/a | projection cache of the Rust preview; Blood draws each picture anew |
| `commands_yield_to_topology_at_the_cache_limit` | n/a | projection cache of the Rust preview; Blood draws each picture anew |
| `direct_preview_preserves_implicit_material_and_shared_depth` | n/a | projection cache of the Rust preview; Blood draws each picture anew |
| `direct_preview_respects_strict_scene_history` | covered | core/scene/preview, core/scene/history |
| `opaque_parts_rebase_edges_and_triangle_ranges_across_edits` | n/a | projection cache of the Rust preview; Blood draws each picture anew |
| `transparency_and_vertex_colors_disable_edge_reuse_until_rollback` | n/a | projection cache of the Rust preview; Blood draws each picture anew |
| `edits_and_rollback_preserve_scene_shading` | covered | core/scene/preview, core/scene/history |
| `mixed_smoothing_and_transformed_instances_use_merged_normals` | n/a | projection cache of the Rust preview; Blood draws each picture anew |

### sculta-core/src/scene.rs

| Test | Status | Where or why |
|---|---|---|
| `incremental_glb_matches_cold_export_after_edits_and_rollback` | covered | Blood test: core/scene/import:scene import: a scene comes back from its GLB with names, groups and f |
| `mesh_views_follow_selection_and_rollback_without_copying_parts` | covered | core/scene/parts, core/scene/groups |
| `instance_views_use_world_space_and_preserve_the_prototype` | covered | core/scene/parts, core/scene/groups |
| `lint_tells_a_sealed_void_from_an_inside_out_shell_outside_the_body` | covered | Blood test: core/scene/lint:scene lint: a sealed void is not an inside-out shell outside the body |
| `cached_part_persists_across_snapshots_and_unverified_still_checks_self_ix` | covered | core/scene/observe |
| `linear_operator_invariance_and_scene_lint_hardening` | covered | core/scene/lint, core/mesh_ops |
| `checkpoint_rollback_latest_and_fifo_eviction` | covered | core/scene/history, mcp: rollback without a tag |
| `parallel_lint_contacts_are_deterministic_and_match_reference` | covered | core/scene/lint: contacts are repeatable |
| `cached_part_self_ix_check_uses_certified_fast_path_and_flags_bad_mesh` | n/a | Rust certificate cache and struct size |
| `observe_with_snapshot_matches_observe_byte_for_byte` | covered | golden scripts recorded from this test (1) |
| `has_part_try_get_part_and_prepopulated_cached_part_cells` | covered | Blood test: core/scene/parts:scene parts: look-ups by name |
| `scene_stays_compact_for_enum_variants` | n/a | Rust certificate cache and struct size |

### sculta-core/src/simd.rs

| Test | Status | Where or why |
|---|---|---|
| `f32x4_ops_and_masks_match_scalar` | n/a | SIMD wrappers |
| `lane_mask_and_store_rgb4_match_scalar` | n/a | SIMD wrappers |
| `png_filters_alpha_mask_and_run_scanners_match_scalar` | n/a | SIMD wrappers |
| `fill_rgb_span_matches_scalar_all_lengths` | n/a | SIMD wrappers |

### sculta-core/src/spatial.rs

| Test | Status | Where or why |
|---|---|---|
| `dual_bvh_contact_accel_matches_reference_across_all_contact_kinds` | covered | core/spatial |
| `section_z_prefilter_and_sorted_loop_chaining_match_topology` | covered | core/spatial |
| `clearance_seed_prefilter_and_compact_dual_bvh_match_bruteforce` | covered | core/spatial |

### sculta-core/src/step_brep.rs

| Test | Status | Where or why |
|---|---|---|
| `step_scratch_reuse_and_validation_fast_paths_preserve_exact_results` | n/a | scratch reuse of the Rust STEP writer |
| `step_scratch_band_mask_and_counting_bucket_reuse` | n/a | scratch reuse of the Rust STEP writer |
| `build_half_edges_paired_bit_and_brep_verts_preserve_closed_and_open_loops` | n/a | scratch reuse of the Rust STEP writer |
| `step_scratch_full_reuse_untagged_snap_escape_and_bspline_match_exact` | covered | core/step_brep: names and splines are written as in Rust |

### sculta-core/src/units.rs

| Test | Status | Where or why |
|---|---|---|
| `names_parse_in_any_case_and_default_is_the_metre` | covered | Blood test: core/units:unit names parse in any case |
| `symbols_and_3mf_names_parse_back` | covered | Blood test: core/units:symbols and 3mf names parse back |

### sculta-core/src/uv.rs

| Test | Status | Where or why |
|---|---|---|
| `normal_matrix_sums_repeats_and_always_has_a_diagonal` | covered | Blood test: core/uv/uv:the normal matrix sums repeats and always has a diagonal |
| `unwrap_lscm_fast_csr_pcg_and_maxrects_are_deterministic_and_fold_free` | covered | core/uv |
| `four_row_spmv_and_parallel_curved_splits_are_deterministic_across_remainders` | covered | core/uv |
| `untagged_curved_meshes_unwrap_without_folds` | covered | Blood test: core/uv/uv:curved meshes without surface tags unwrap without folds |
| `folded_and_degenerate_faces_still_get_usable_uvs` | covered | core/uv |

### sculta-core/src/uv_policy.rs

| Test | Status | Where or why |
|---|---|---|
| `int4_policy_is_deterministic_and_routes_distinct_shapes` | covered | core/uv_policy |
| `int4_policy_handles_nan_and_empty_safely` | covered | core/uv_policy |
| `int4_split_ranker_prefers_high_gain_neck_cut` | covered | core/uv_policy |

### sculta-core/tests/adversarial_soundness.rs

| Test | Status | Where or why |
|---|---|---|
| `pinch_vertex_two_tetrahedra_detected_as_non_manifold` | covered | core/invariants: pinched meshes; core/scene/parts: a pinched vertex |
| `pinch_vertex_two_cubes_sharing_corner_detected_as_non_manifold` | covered | core/invariants: pinched meshes; core/scene/parts: a pinched vertex |
| `malformed_deserialized_mesh_oob_indices_never_panics` | covered | core/dev/fuzz and core/features: broken meshes give finite facts |
| `bvh_exponentially_skewed_centroids_no_stack_overflow` | gap | stack depth of the overlap check on exponentially placed shells: no Blood test |
| `balanced_pm45_diagonal_fins_clear_and_detect_overlap` | covered | core/boolean/soundness |
| `micro_scale_nested_boxes_and_self_intersections_detected` | covered | core/boolean/soundness |
| `under_fuzzed_ops_produce_valid_watertight_solids` | covered | golden scripts recorded from this test (7) |

### sculta-core/tests/bevel_export_tris.rs

| Test | Status | Where or why |
|---|---|---|
| `exporters_write_exactly_the_triangles_of_a_bevelled_prop` | gap | an export writes exactly the triangles of a bevelled part: no Blood test |
| `box_bevels_add_a_predictable_number_of_triangles` | covered | Blood test: core/ops/issues_bevel:box bevels add a known number of triangles |

### sculta-core/tests/boolean_nudge_branches.rs

| Test | Status | Where or why |
|---|---|---|
| `each_kind_of_shift_is_reported_with_its_distance` | covered | core/boolean/nudge, core/scene/modeling: empty results |
| `thin_result_suppression_is_reported` | covered | core/boolean/nudge, core/scene/modeling: empty results |
| `exact_controls_report_nothing` | covered | Blood test: core/boolean/nudge:exact controls report nothing |
| `thin_result_suppression_is_a_note_not_an_approximation` | covered | core/boolean/nudge, core/scene/modeling: empty results |

### sculta-core/tests/boolean_nudge_policy.rs

| Test | Status | Where or why |
|---|---|---|
| `raw_owned_borrowed_batch_report_in_scope_and_keep_behaviour_outside` | covered | core/boolean/nudge, core/scene/modeling: empty results |
| `only_a_permissive_scene_takes_a_shifted_result` | covered | Blood test: core/boolean/nudge:only a permissive scene takes a shifted result |

### sculta-core/tests/boolean_seams.rs

| Test | Status | Where or why |
|---|---|---|
| `two_holes_in_a_line_leave_a_closed_board` | covered | core/boolean/seams and box_fuzz |
| `many_holes_in_one_face_leave_a_closed_board` | covered | core/boolean/seams and box_fuzz |
| `many_holes_in_several_faces_leave_a_closed_board` | covered | core/boolean/seams and box_fuzz |
| `round_prisms_with_different_facets_intersect_closed` | covered | Blood test: core/boolean/seams:round prisms with different facets intersect closed |

### sculta-core/tests/box_boolean_fuzz.rs

| Test | Status | Where or why |
|---|---|---|
| `issue_190_box_boolean_fuzz` | covered | core/boolean/seams and box_fuzz |
| `issue_190_three_box_union` | covered | core/boolean/seams and box_fuzz |
| `issue_190_edge_touching_union_is_exact` | covered | core/boolean/seams and box_fuzz |
| `issue_190_touching_intersect_stays_empty` | covered | core/boolean/seams and box_fuzz |
| `issue_190_cut_edge_closing_through_both_ends` | covered | core/boolean/seams and box_fuzz |
| `tangent_cut_preserves_the_original_mesh_and_batched_holes` | covered | Blood test: core/boolean/box_fuzz:tangent cut preserves the original mesh and batched holes |
| `edge_against_face_distinguishes_tangency_from_penetration` | covered | Blood test: core/boolean/box_fuzz:edge against face distinguishes tangency from penetration |
| `cavity_touching_a_reentrant_edge_is_not_a_second_solid` | covered | core/boolean/seams and box_fuzz |
| `cavity_crossing_the_outer_wall_still_reports_overlap` | covered | Blood test: core/boolean/box_fuzz:cavity crossing the outer wall still reports overlap |

### sculta-core/tests/clearance_fit.rs

| Test | Status | Where or why |
|---|---|---|
| `transverse_face_piercing_has_a_shared_witness` | covered | core/spatial |
| `contact_coplanar_and_positive_gap` | covered | core/spatial |
| `issue_142_flush_stacked_parts_report_contact_not_intersecting` | covered | golden scripts recorded from this test (2) |
| `contact_band_scales_with_part_size` | covered | Blood test: core/spatial/spatial:contact band scales with part size |
| `contained_islands_are_independent_of_order` | covered | core/spatial |
| `empty_mesh_has_no_contact` | covered | core/spatial |
| `translated_boxes_agree_with_analytical_distance` | covered | Blood test: core/spatial/spatial:translated boxes agree with the analytic distance |
| `issue_813_analytic_coaxial_clearance_is_rotation_and_segs_invariant` | covered | core/spatial |
| `analytic_clearance_reports_eccentricity_interference_shielding_and_mesh_fallback` | covered | Blood test: core/spatial/spatial:analytic clearance: eccentric, interference, shielded pair and mesh fa |

### sculta-core/tests/core_api_batch.rs

| Test | Status | Where or why |
|---|---|---|
| `box_numbering` | covered | core/mesh_api, core/deform |
| `winding_plan_flips_the_odd_faces_of_each_component` | covered | Blood test: core/mesh_api:winding plan flips the odd faces of each component |
| `masked_shells_takes_any_shell_back_out_as_it_went_in` | covered | core/mesh_api, core/deform |
| `masked_shells_refuses_masks_that_are_not_some_of_the_shells` | covered | core/mesh_api, core/deform |
| `bounds_positions_resize_about_an_anchor` | covered | Blood test: core/mesh_api:bounds positions resize about an anchor |
| `taper_positions_narrow_a_post_away_from_the_origin` | covered | core/mesh_api, core/deform |
| `the_taper_operation_keeps_the_near_end_and_widens_towards_the_far_one` | covered | core/deform: taper, wave heights |
| `wave_heights_give_one_bump_or_a_train` | covered | core/deform: taper, wave heights |
| `wave_motion_selects_the_distance` | covered | core/deform: taper, wave heights |
| `vertex_normals_by_area_and_by_ellipsoid` | covered | Blood test: core/mesh_api:vertex normals by area and by ellipsoid |
| `skin_link_path_spaces_stations_by_tube_diameter` | covered | Blood test: core/mesh_api:skin link path spaces stations by tube diameter |
| `skin_link_path_counts_whole_diameters_despite_rounding` | covered | core/mesh_api, core/deform |
| `x_segment_transform_lays_the_mesh_along_a_segment` | covered | Blood test: core/mesh_api:x segment transform lays the mesh along a segment |
| `box_frame_turns_the_edges_into_bars_of_known_volume` | covered | Blood test: core/box_grid:frame turns the edges into bars of known volume |

### sculta-core/tests/core_modeling_gaps.rs

| Test | Status | Where or why |
|---|---|---|
| `test_sketch2d_primitives_and_areas` | covered | core/sketch2d |
| `test_sketch2d_fillet_chamfer_and_offset` | covered | core/sketch2d |
| `test_sketch2d_booleans_and_extrude_region` | covered | core/sketch2d |
| `fuzz_sketch2d_booleans_and_extrusion_watertight` | covered | core/sketch2d |
| `test_swing_and_slide_clearance_and_connectivity` | covered | core/spatial: swing and slide |
| `test_smooth_boolean_union_cut_intersect_and_materials` | covered | core/sdf_blend and dev/fuzz |
| `fuzz_smooth_boolean_always_watertight` | covered | core/sdf_blend and dev/fuzz |
| `test_repair_mesh_heals_holes_unwelded_winding_degenerate_and_nonmanifold` | covered | core/repair and core/convert tests |
| `test_convert_with_repair_flag_heals_open_obj` | covered | core/repair and core/convert tests |

### sculta-core/tests/csg_localized.rs

| Test | Status | Where or why |
|---|---|---|
| `a_union_with_a_separate_tool_shows_both_parts_as_they_were` | covered | Blood test: core/boolean/localized:a union with a separate tool shows both parts as they were |
| `a_cut_that_misses_changes_nothing` | covered | Blood test: core/boolean/localized:a cut that misses changes nothing |
| `sequential_holes_keep_exact_volume_and_genus` | covered | Blood test: core/boolean/localized:sequential holes keep exact volume and genus |
| `overlapping_and_edge_cuts_commute` | covered | core/boolean/localized |
| `sequential_bosses_union_volume` | covered | Blood test: core/boolean/localized:sequential bosses union volume |
| `batch_cut_matches_sequential_cuts` | covered | Blood test: core/boolean/localized:batch cut matches sequential cuts |
| `sub_weld_crossing_on_thin_sliver_stays_clean` | covered | core/boolean/localized |
| `flush_coplanar_boss_stays_single_component` | covered | core/boolean/localized |

### sculta-core/tests/decimate_intersections.rs

| Test | Status | Where or why |
|---|---|---|
| `thin_pipe_stays_clean_and_keeps_its_settings` | ported | tests/golden/scripts/port_decimate_* (strict mode refuses a surface that crosses itself) |
| `finely_divided_long_pipe_stays_clean` | ported | tests/golden/scripts/port_decimate_* (strict mode refuses a surface that crosses itself) |
| `close_concentric_spheres_stay_clean_and_repeatable` | ported | tests/golden/scripts/port_decimate_* (strict mode refuses a surface that crosses itself) |
| `nearly_touching_coaxial_tori_far_from_the_origin_stay_clean` | ported | tests/golden/scripts/port_decimate_* (strict mode refuses a surface that crosses itself) |
| `an_input_that_already_overlaps_still_reaches_the_exact_goal` | gap | an input that already overlaps still reaches the exact face goal: no Blood test |

### sculta-core/tests/feature_extraction.rs

| Test | Status | Where or why |
|---|---|---|
| `concave_faces_are_sampled_on_their_surface` | covered | core/features, golden scripts |
| `box_planes_symmetry_and_wall_thickness` | covered | Blood test: core/features/features:box planes, symmetry, wall thickness and summary |
| `pipe_detects_boss_bore_and_wall_thickness` | covered | core/features, golden scripts |
| `flange_with_five_holes_survives_stl_and_glb_roundtrip` | gap | features after an STL and GLB round trip, and flat rim chamfers read as planes: no Blood test |
| `horizontal_bore_and_asymmetry_detection` | covered | core/features, golden scripts |
| `sphere_and_torus_do_not_produce_false_cylinders` | covered | core/features, golden scripts |
| `shelled_box_measures_wall_thickness` | covered | core/features, golden scripts |
| `wall_thickness_p01_and_small_face_fallback` | covered | core/features, golden scripts |
| `analytic_surfaces_give_machine_exact_bore_radius_even_at_low_segs` | covered | core/features, golden scripts |
| `flat_rim_chamfers_are_planes_not_cylinders` | gap | features after an STL and GLB round trip, and flat rim chamfers read as planes: no Blood test |
| `coarse_stl_cylinders_keep_their_full_ring` | covered | core/features, golden scripts |

### sculta-core/tests/fuzz_converter.rs

| Test | Status | Where or why |
|---|---|---|
| `fuzz_4000_adversarial_bytes_across_all_importers_zero_panics_zero_nans` | covered | core/convert/fuzz: hostile payloads |
| `fuzz_250_random_multi_hop_format_chains_preserve_geometry_and_units` | covered | core/convert/fuzz: multi-hop chains and special names |
| `fuzz_multipart_and_axis_roundtrips_with_special_names` | covered | core/convert/fuzz: multi-hop chains and special names |
| `fuzz_deep_3mf_components_and_ply_off_variants` | covered | Blood test: core/convert/fuzz:deep 3MF components and PLY and OFF variants |

### sculta-core/tests/fuzz_features.rs

| Test | Status | Where or why |
|---|---|---|
| `fuzz_malformed_degenerate_and_nan_meshes_never_panic` | covered | core/features: broken soups and extreme scales |
| `fuzz_60_random_multi_bore_plates_exact_recovery` | gap | random bore plates, oblique cylinders and no false cylinders: core/features has fixed cases only |
| `fuzz_oblique_cylinders_and_counterbored_coaxial_holes` | gap | random bore plates, oblique cylinders and no false cylinders: core/features has fixed cases only |
| `fuzz_negative_shapes_no_false_cylinders` | gap | random bore plates, oblique cylinders and no false cylinders: core/features has fixed cases only |
| `fuzz_100_random_complex_cad_parts_determinism_and_finiteness` | gap | random bore plates, oblique cylinders and no false cylinders: core/features has fixed cases only |
| `fuzz_extreme_scales_and_huge_translations` | covered | core/features: broken soups and extreme scales |
| `cache_invalidation_on_mutation_and_cow_rollback` | covered | core/scene tests: rollback restores parts |

### sculta-core/tests/fuzz_invariants.rs

| Test | Status | Where or why |
|---|---|---|
| `test_10000_fuzzed_modeling_operations_zero_crashes_zero_nans` | covered | dev/fuzz: strict chains, replayed GLB bytes, identical exports, hostile importers |
| `test_strict_transactional_fuzz_100_percent_watertight` | covered | dev/fuzz: strict chains, replayed GLB bytes, identical exports, hostile importers |
| `test_deterministic_byte_identical_glb_replay` | covered | dev/fuzz: strict chains, replayed GLB bytes, identical exports, hostile importers |
| `test_seeded_extreme_argument_chains_end_valid_or_in_a_clean_error` | covered | dev/fuzz: strict chains, replayed GLB bytes, identical exports, hostile importers |
| `test_exports_are_byte_identical_across_runs_and_threads` | covered | dev/fuzz: strict chains, replayed GLB bytes, identical exports, hostile importers |
| `test_import_parsers_adversarial_fuzz_zero_panics_zero_nans` | covered | dev/fuzz: strict chains, replayed GLB bytes, identical exports, hostile importers |
| `test_issue_245_bevel_vertical_on_boolean_union_produces_bevel_strips` | covered | core/boolean/diagnosis: vertical bevels on a union |
| `test_issue_172_assign_material_honors_sides_and_all_selectors` | covered | core/boolean/seams and lang tests: materials by selector |

### sculta-core/tests/glb_dropped_features.rs

| Test | Status | Where or why |
|---|---|---|
| `scene_warning_reports_dropped_features_for_assets` | covered | core/import and core/scene/import: dropped texture features |

### sculta-core/tests/icosphere.rs

| Test | Status | Where or why |
|---|---|---|
| `counts_follow_the_subdivision_formulas` | covered | Blood test: core/primitives/ported:icosphere counts follow the subdivision formulas |
| `every_level_is_one_closed_ball` | covered | Blood test: core/primitives/ported:every icosphere level is one closed ball nearing the sphere |
| `vertices_are_on_the_sphere_and_volume_approaches_it` | covered | core/primitives: icosphere |
| `builds_are_repeatable_and_limits_hold` | covered | core/primitives: icosphere |

### sculta-core/tests/issue_regressions.rs

| Test | Status | Where or why |
|---|---|---|
| `overlap_check_is_near_linear_on_thousands_of_shells` | gap | time of the overlap check on thousands of shells: no limit is tested |
| `strict_eval_path_on_slivers_is_fast_and_ok` | gap | time of the overlap check on thousands of shells: no limit is tested |
| `overlap_check_detects_crossing_contained_and_coplanar_shells` | covered | core/boolean/soundness, core/scene/parts |
| `a_unit_drill_goes_through_a_block_of_any_size` | covered | core/scene/modeling: cuts work at every scale |
| `millimetre_plate_small_hole_is_clean` | covered | core/scene/modeling: cuts work at every scale |
| `unresolvable_ratio_fails_loudly_never_silently` | covered | core/scene/modeling: cuts work at every scale |
| `strict_rejects_single_shell_self_intersection` | covered | core/scene/observe and parts |
| `a_negative_extrude_takes_material_away_from_any_side` | covered | core/ops negative extrude tests |
| `extrude_zero_distance_is_rejected` | covered | core/ops negative extrude tests |
| `tube_repeated_closing_and_foldback_paths` | covered | core/curves: tapered tube path drops repeats |
| `tube_and_sweep_keep_their_full_width_through_a_right_angle` | ported | tests/golden/scripts/port_tube_*, port_sweep_* |
| `closed_square_tube_and_sweep_reach_full_radius_at_every_corner` | ported | tests/golden/scripts/port_tube_*, port_sweep_* |
| `corners_sit_on_the_true_bisector_for_unequal_legs_and_sharp_turns` | ported | tests/golden/scripts/port_tube_*, port_sweep_* |
| `straight_paths_keep_their_rings_and_frame_orientation` | ported | tests/golden/scripts/port_tube_*, port_sweep_* |
| `closed_vertical_loops_keep_their_profile_roll` | ported | tests/golden/scripts/port_tube_*, port_sweep_* |
| `a_finely_segmented_arc_keeps_its_section` | ported | tests/golden/scripts/port_tube_*, port_sweep_* |
| `a_non_planar_sweep_keeps_the_exact_profile_along_every_run` | ported | tests/golden/scripts/port_tube_*, port_sweep_* |
| `a_path_that_turns_straight_back_is_a_named_error` | ported | tests/golden/scripts/port_tube_*, port_sweep_* |
| `a_segment_too_short_for_its_miter_is_a_named_error` | ported | tests/golden/scripts/port_tube_*, port_sweep_* |
| `cut_or_intersect_with_empty_result_never_returns_a_skin` | covered | core/scene/modeling: an empty result is refused |
| `inset_border_is_exactly_amount_wide_on_every_side` | covered | core/ops/inset |
| `inset_that_cannot_fit_or_is_not_positive_is_an_error` | covered | core/ops/inset |
| `text3d_names_unsupported_characters` | ported | tests/golden/scripts/port_text3d_unsupported_char |
| `a_loft_takes_each_elevation_once` | ported | tests/golden/scripts/port_loft_elevations_* |
| `revolve_rejects_negative_and_non_finite_radii` | covered | core/primitives: revolve refuses bad profiles |
| `remesh_bisect_direct_watertight_across_offsets_and_hollow_shells` | covered | core/remesh: bisect and remesh |
| `issue_188_blueprint_draws_outlines_of_smooth_surfaces` | covered | core/render/blueprint: every view outlines a smooth surface |
| `issue_184_hole_bridge_never_runs_through_its_own_hole` | covered | core/cdt: random stars and grids; core/boolean/seams |
| `second_hole_bridges_into_the_correct_copy_of_a_shared_vertex` | covered | core/cdt: random stars and grids; core/boolean/seams |
| `seeded_plates_with_many_holes_stay_watertight` | covered | core/cdt: random stars and grids; core/boolean/seams |
| `bisect_preserves_the_open_boundary_of_a_missing_face` | covered | core/remesh: bisect of an open sheet |
| `issue_187_glb_primitive_without_material_keeps_the_default` | ported | tests/golden/scripts/port_glb_default_material |
| `issue_282_shell_open_top_on_cone_is_byte_deterministic` | covered | core/ops/issues_shell |
| `test_issue_183_concave_quad_triangulation_and_glb` | covered | core/mesh_tri: dart quads |
| `test_issue_186_section_loops_scale_invariant` | gap | section loops at metre and millimetre scale: core/spatial counts loops at one scale |
| `issue_281_gear_shell_top_tear` | covered | core/ops/issues_shell: gear shells |
| `stl_over_face_budget_says_too_many_triangles` | covered | cli_e2e: face budget |
| `issue_398_loft_preserves_profile_corners` | covered | core/primitives/shapes: loft matches reference |
| `obj_and_stl_weld_coincident_vertices_without_losing_small_triangles` | ported | tests/golden/scripts/port_obj_coincident and port_stl_* |
| `relief_band_keeps_both_cut_planes` | covered | core/boolean/seams |
| `glb_import_accepts_indexed_and_nonindexed_triangle_strips` | ported | tests/golden/scripts/port_glb_strip, port_glb_fan |
| `every_extension_that_an_export_error_lists_can_be_written` | covered | core/export and core/scene/export: refused formats |
| `an_unsupported_extension_is_led_to_the_closest_supported_one` | covered | core/export and core/scene/export: refused formats |
| `a_refused_export_to_a_path_names_the_route_and_leaves_no_file` | covered | core/export and core/scene/export: refused formats |
| `issue_795_scale_invariant_selectors_and_uppercase_coord_axes` | covered | core/selector: at any scale |
| `issue_825_importers_share_single_imported_tag_allocation` | gap | importers share one tag allocation: a Rust memory detail, tags themselves are checked |
| `issue_819_strict_rejects_inverted_outer_shell_but_allows_cavities` | covered | core/scene/parts: inside-out shells are refused |
| `issue_799_inset_merges_coplanar_regions_on_boolean_and_bisected_faces` | covered | core/ops/inset and issues_shell |
| `planar_triangle_joins_pair_the_two_sides_of_a_flat_hinge` | gap | pairing of planar triangles across a hinge: used by GLB export, no direct Blood test |
| `planar_triangle_joins_need_a_fold_below_the_limit_and_equal_attributes` | gap | pairing of planar triangles across a hinge: used by GLB export, no direct Blood test |
| `issue_818_invariants_tri_fast_path_matches_general_path` | n/a | Rust triangle fast path |
| `issue_829_pinched_vertex_skips_bad_edge_diagnosis_with_identical_message` | covered | Blood test: core/scene/parts:scene parts: a pinched vertex has no bad edges to name |
| `issue_828_817_823_self_intersection_predicates_and_bvh_self_walk_agree` | covered | core/boolean/soundness and core/scene/lint |
| `issue_826_827_stl_binary_and_ascii_fast_paths_preserve_weld_and_errors` | ported | tests/golden/scripts/port_stl_* |
| `issue_820_indexed_triangles_export_and_glb_roundtrip` | covered | core/export: indexed triangles |
| `shelling_gears_with_narrow_tooth_necks_keeps_a_solid` | covered | core/ops/issues_shell: gear shells with narrow necks |
| `issue_763_many_vertex_360pt_knob_boolean_exact_without_shift` | ported | tests/golden/scripts/port_knob_360_* |
| `issue_788_symmetric_bevel_miter_creases_and_2x_ssaa` | gap | bevel miter creases in the preview at 25 and 40 degrees: no Blood test |
| `issue_146_svg_blueprint_hlr_and_adaptive_vol` | covered | core/render/blueprint: nine edges |
| `issue_845_obj_import_handles_cr_only_records` | ported | tests/golden/scripts/port_obj_cr_only |
| `issue_838_839_bevel_all_skips_flat_diagonals_and_rim_warns_skipped_holes` | covered | Blood test: core/ops/issues_bevel:all skips flat diagonals and rims tell of holes |
| `extrusion_holes_must_be_inside_and_apart` | covered | core/sketch2d, core/primitives: extrude with a hole |
| `issue_850_facets_mitred_roof_winding_check_and_tags` | covered | core/ops/bevel tests |
| `issue_852_grid_on_faces_clips_leaning_tapered_and_holed_faces` | covered | core/ops/faces: grids |

### sculta-core/tests/kernel_tests.rs

| Test | Status | Where or why |
|---|---|---|
| `adjacency_preserves_face_order_and_directed_edge_multiplicity` | covered | core/mesh_api |
| `test_coplanar_union_exact_watertight` | covered | core/scene/modeling: shared planes |
| `test_transactional_checkpoint_and_rollback` | covered | core/scene/history and modeling |
| `test_semantic_selectors_extrude_inset_subsurf` | covered | core/scene/history and modeling |
| `test_all_12_benchmark_geometries_and_export` | covered | dev/fuzz: every shape over 300 seeds |
| `test_chained_top_and_bottom_rim_bevel_matches_outer_rim` | covered | core/scene/modeling: both rims |
| `test_pbr_materials_spatial_queries_and_headless_png_renderer` | covered | golden scripts and core/render, core/export tests |
| `test_pipe_loft_thread_creased_subsurf_and_3mf_export` | covered | golden scripts and core/render, core/export tests |
| `test_step_blueprint_svg_sweep_and_text3d` | covered | golden scripts and core/render, core/export tests |
| `test_strict_patterns_zero_vol_and_scale_invariant_csg` | covered | core/scene/modeling |
| `test_glb_yup_roundtrip_legacy_compat_and_import_fixes` | covered | core/convert: axis conversion, core/scene/import |
| `test_ergonomics_radial_axis_disjoint_array_caps_and_high_segs` | covered | core/ops/issues_shell: rings and rows |
| `test_bevel_xy_clamping_solidify_guard_and_bvh_self_intersection` | covered | core/ops/issues_bevel |
| `test_rim_breaking_scallop_cuts` | covered | core/boolean/diagnosis and localized |
| `test_batch_hole_rows_8_to_20_holes_all_scales` | covered | core/boolean/diagnosis and localized |
| `test_twisted_loft_shell_cut_and_scale_invariant_vol` | covered | core/scene/parts, core/ops/issues_shell |
| `test_strict_volume_floor_is_relative_to_the_part` | covered | core/scene/parts, core/ops/issues_shell |
| `test_shell_preserves_walls_on_notches_and_holes` | covered | core/scene/parts, core/ops/issues_shell |
| `test_bevel_vertical_after_hole_cut_and_curved_wall_guard` | covered | core/scene/modeling: bevel after a cut |
| `test_snapshot_restores_last_modified_and_mesh_materials` | covered | core/scene/history |
| `test_unit_scale_tiny_hole_and_close_shell_holes` | covered | core/ops/issues_shell: walls that meet between holes |
| `test_sweep_and_sweep_advanced_share_initial_frame` | covered | core/primitives: sweep |
| `test_deform_curve_on_3d_bezier_has_no_false_self_intersection` | covered | core/deform: curve deform |
| `test_issue_82_glb_base_color_srgb_to_linear_roundtrip` | covered | lang/glb tests: materials |
| `test_issue_93_open_top_requires_flat_top_face` | covered | core/ops/issues_shell |
| `test_issue_94_bevel_general_polyhedron_is_deterministic` | covered | golden scripts recorded from this test (1) |
| `test_issue_81_remesh_voxel_preserves_center_all_axes` | covered | core/remesh |
| `test_issue_78_high_res_twisted_loft_shell_and_cut` | covered | core/ops/issues_shell: twisted lofts |
| `test_glb_analytic_surfaces_and_quads_roundtrip` | covered | lang/glb: round trips |

### sculta-core/tests/lint_codes_doc.rs

| Test | Status | Where or why |
|---|---|---|
| `lint_codes_are_documented` | gap | the lint codes listed in the documentation are not compared with the code |
| `lint_codes_doc_handles_crlf` | gap | the lint codes listed in the documentation are not compared with the code |

### sculta-core/tests/mcp_ergonomics.rs

| Test | Status | Where or why |
|---|---|---|
| `scalar_persistence_and_transactional_restore` | covered | core/scene/history and lang/state: scalars |
| `merged_scene_mesh_preserves_materials_and_bbox` | covered | core/scene/parts: merged scene |
| `render_preview_scene_and_bytes_contain_both_part_colors` | covered | core/scene/preview |
| `export_blueprint_svg_scene_spans_all_parts` | covered | core/scene/preview |
| `scene_revision_staleness_and_view_bytes_helpers` | covered | core/scene/history: staleness |
| `observations_keep_small_nonzero_volumes_visible` | covered | Blood test: core/scene/observe:scene observe: small volumes stay visible |
| `volume_diffs_use_the_part_scale` | covered | Blood test: core/scene/observe:scene observe: volume changes are judged at the size of the part |

### sculta-core/tests/near_contact.rs

| Test | Status | Where or why |
|---|---|---|
| `near_contact_retains_box_volume_and_topology` | covered | core/boolean/seams: near contact |
| `cutting_faces_retain_material_tags_and_reversed_planes` | covered | Blood test: core/boolean/seams:cutting faces retain material, tags and reversed planes |
| `a_sheared_box_keeps_its_shape` | covered | Blood test: core/boolean/seams:a sheared box keeps its shape |

### sculta-core/tests/obj_comments.rs

| Test | Status | Where or why |
|---|---|---|
| `comments_may_follow_any_record` | covered | Blood test: core/import/import:OBJ comments may follow any record |
| `a_trailing_backslash_continues_a_record` | covered | Blood test: core/import/import:OBJ trailing backslash continues a record |
| `a_continuation_at_the_end_of_the_file_is_an_error` | covered | Blood test: core/import/import:OBJ continuation at the end of the file is an error |
| `the_part_reader_joins_continued_records` | covered | Blood test: core/import/import:OBJ part reader joins continued records |

### sculta-core/tests/regression_fixes.rs

| Test | Status | Where or why |
|---|---|---|
| `flat_normals_follow_mixed_face_offsets_and_repair_late_degeneracy` | covered | core/mesh_ops: shading normals |
| `corner_normals_stay_in_face_order_across_group_cache_evictions` | gap | normals across cache groups, weighted corners, coplanar seeds and slivers: core/mesh_ops checks the common cases only |
| `identical_smoothing_masks_keep_distinct_fallbacks_when_normals_cancel` | covered | core/mesh_ops: shading normals |
| `short_faces_keep_fallback_normals_for_missing_vertices` | covered | core/mesh_ops: shading normals |
| `weighted_corner_normals_distinguish_edges_from_polygon_diagonals` | gap | normals across cache groups, weighted corners, coplanar seeds and slivers: core/mesh_ops checks the common cases only |
| `coplanar_groups_compare_each_triangle_to_the_original_seed` | gap | normals across cache groups, weighted corners, coplanar seeds and slivers: core/mesh_ops checks the common cases only |
| `weighted_quad_shares_coordinates_without_changing_normal_or_area` | covered | core/mesh_ops: shading normals |
| `degenerate_corner_fallback_keeps_area_weights_in_all_shading_modes` | covered | core/mesh_ops: shading normals |
| `corner_weights_stay_aligned_across_degenerate_faces` | gap | normals across cache groups, weighted corners, coplanar seeds and slivers: core/mesh_ops checks the common cases only |
| `weighted_normals_keep_the_last_bit_of_a_full_fan` | covered | core/mesh_ops: shading normals |
| `weighted_normals_apply_primary_face_across_mask_boundaries` | covered | core/mesh_ops: shading normals |
| `zero_area_slivers_still_get_unit_normals` | gap | normals across cache groups, weighted corners, coplanar seeds and slivers: core/mesh_ops checks the common cases only |
| `glb_welds_repeated_corners_but_preserves_seams` | covered | lang/glb: merge and materials |
| `glb_welds_flat_meshes_into_compact_u16_primitives_per_material` | covered | lang/glb: merge and materials |
| `unwrapping_long_tubes_is_repeatable_fold_free_and_fills_the_atlas` | gap | UV unwrap of very long tubes without folds: core/uv checks folds on other shapes |
| `every_view_frames_an_elongated_beam` | covered | core/render: every view |
| `a_thousand_disjoint_shells_are_checked_quickly_and_exactly` | gap | time of the check on a thousand shells: correctness is in core/boolean/soundness |
| `test_glb_omits_unused_texcoord0_and_welds_smooth_vertices_without_45deg_splits` | covered | lang/glb: textures and UVs make the round trip, core/export |
| `test_glb_import_keeps_texcoord0_through_a_round_trip` | covered | lang/glb: textures and UVs make the round trip, core/export |
| `a_glb_leads_from_each_material_slot_to_its_image_and_sampler` | covered | lang/glb: textures and UVs make the round trip, core/export |
| `imported_images_equal_the_originals_and_scenes_share_them` | covered | lang/glb: textures and UVs make the round trip, core/export |
| `scene_preserves_distinct_texture_samplers` | gap | distinct samplers, image format refusals and aliased image budgets: no Blood test |
| `images_need_uvs_on_export_and_a_usable_format_and_uv_set_on_import` | gap | distinct samplers, image format refusals and aliased image budgets: no Blood test |
| `test_glb_import_applies_khr_texture_transform_to_texcoord0` | covered | golden scripts recorded from this test (1) |
| `aliased_images_cannot_make_the_import_copy_more_than_the_file_holds` | gap | distinct samplers, image format refusals and aliased image budgets: no Blood test |
| `test_auto_smooth_default_propagation_and_smooth_render` | covered | core/mesh_ops: smoothing angle |
| `test_concave_loft_alignment_hollow_loft_and_3d_sheet` | covered | core/primitives: loft ring with a wall |
| `remeshing_a_distant_box_preserves_its_volume_and_winding` | covered | core/remesh |
| `glb_import_reads_quantized_positions` | ported | tests/golden/scripts/port_glb_quantized_* |
| `glb_import_names_a_required_compression_extension` | ported | tests/golden/scripts/port_glb_required_* |
| `summary_reports_non_finite_vertices` | covered | core/invariants: NaN meshes |
| `test_uv_unwrap_analytic_developable_cyl_cone_crosspipe_sphere_and_torus` | covered | core/uv |

### sculta-core/tests/repeatable_results.rs

| Test | Status | Where or why |
|---|---|---|
| `hull_faces_keep_their_order` | covered | core/ops/points: hull |
| `imprint_outline_keeps_its_order` | covered | core/ops/faces: imprint outline |
| `repair_fills_touching_holes_the_same_way` | covered | core/repair |
| `one_sided_strips_get_the_same_winding_and_error` | covered | core/repair |
| `dae_without_a_position_input_reads_the_first_source` | gap | DAE without a POSITION input: no Blood test |

### sculta-core/tests/step_analytic_brep.rs

| Test | Status | Where or why |
|---|---|---|
| `flange_4_bore_lifts_to_exact_analytic_brep_step` | covered | core/step_brep tests |
| `cross_drilled_pipe_tee_lifts_curved_curved_ssi_bspline` | covered | core/step_brep tests |
| `equal_radius_orthogonal_pipe_tee_handles_tangential_saddle` | covered | core/step_brep tests |
| `hex_nut_keeps_flat_hex_planes_and_lifts_only_circular_bore` | covered | core/step_brep tests |
| `oblique_miter_cut_cylinder_emits_exact_ellipse` | covered | core/step_brep tests |
| `cone_frustum_pipe_sphere_and_torus_all_lift_cleanly` | covered | core/step_brep tests |
| `revolve_stepped_shaft_lifts_to_cylinders_cones_and_planes` | covered | core/step_brep tests |
| `mirror_scale_and_radial_pattern_preserve_analytic_surfaces` | covered | core/step_brep tests |
| `mixed_analytic_and_faceted_solid_stitches_watertight` | covered | core/step_brep tests |
| `coplanar_union_merges_planes_and_multi_solid_scene_units_work` | covered | Blood test: core/step_brep/step_brep:coplanar faces merge and a scene holds two solids |
| `beveled_shelled_enclosure_lifts_outer_and_inner_fillet_cylinders` | covered | core/step_brep tests |
| `shelled_cylinder_cup_and_chamfered_cylinder_cone` | covered | core/step_brep tests |
| `mitered_tube_elbow_and_circular_arc_tube_lift_to_exact_conics` | covered | core/step_brep tests |
| `bevel_all_box_and_coaxial_dome_pipe_lift_cleanly` | covered | core/step_brep tests |
| `ap214_colors_and_multi_part_assembly_hierarchy_emit_valid_step` | covered | Blood test: core/step_brep/step_brep:colours and groups make an assembly |

### sculta-core/tests/stl_facets.rs

| Test | Status | Where or why |
|---|---|---|
| `ascii_stl_does_not_join_vertices_across_facets` | ported | tests/golden/scripts/port_stl_* |
| `ascii_stl_ignores_triangles_with_repeated_vertices_like_binary_stl` | ported | tests/golden/scripts/port_stl_* |
| `ascii_stl_accepts_mixed_case_keywords_and_welds_shared_edges` | ported | tests/golden/scripts/port_stl_* |
| `ascii_stl_rejects_misplaced_or_incomplete_facets_even_after_a_valid_face` | ported | tests/golden/scripts/port_stl_* |

### sculta-core/tests/units_export.rs

| Test | Status | Where or why |
|---|---|---|
| `the_unit_of_a_3mf_changes_its_label_and_nothing_else` | covered | core/export, core/step_brep, core/scene/export and import tests |
| `step_declares_its_length_unit_and_accuracy` | covered | core/export, core/step_brep, core/scene/export and import tests |
| `exports_without_a_unit_mean_metres` | covered | core/export, core/step_brep, core/scene/export and import tests |
| `an_fbx_export_names_the_glb_route` | covered | Blood test: core/export/export:an FBX export names the GLB route |
| `single_part_glb_preserves_the_selected_name_in_bytes_and_on_disk` | covered | core/export, core/step_brep, core/scene/export and import tests |
| `single_part_glb_keeps_its_name_when_an_export_pivot_moves_the_node` | covered | core/export, core/step_brep, core/scene/export and import tests |
| `glb_positions_are_metres` | covered | Blood test: core/export/export:GLB positions are metres |
| `unitless_formats_keep_model_numbers` | covered | Blood test: core/export/export:unitless formats keep model numbers and metres are the default |
| `a_scene_exports_in_its_unit` | covered | core/export, core/step_brep, core/scene/export and import tests |
| `undo_and_rollback_bring_the_unit_back` | covered | Blood test: core/scene/export:scene export: undo and rollback bring the unit back |
| `scene_glb_scales_positions_and_node_translations` | covered | Blood test: lang/glb:glb: part pivots move the node, not the part |
| `glb_assets_arrive_in_the_scene_unit_and_unitless_assets_unscaled` | covered | core/export, core/step_brep, core/scene/export and import tests |

### sculta-core/tests/universal_converter.rs

| Test | Status | Where or why |
|---|---|---|
| `full_13x18_format_conversion_matrix_preserves_geometry` | covered | Blood test: core/convert/convert:full format conversion matrix preserves geometry |
| `unit_scaling_across_unit_bearing_and_unitless_formats` | covered | Blood test: core/convert/convert:unit scaling across unit-bearing and unitless formats |
| `axis_conversion_between_yup_and_zup` | covered | core/convert tests |
| `multipart_scene_preservation_and_merge_mode` | covered | core/convert tests |
| `ply_ascii_binary_le_binary_be_and_colors` | covered | core/convert tests |
| `off_variants_and_colors` | covered | Blood test: core/convert/convert:COFF with float colours |
| `threemf_components_transforms_materials_and_mirror_winding` | covered | core/convert tests |
| `gltf_external_bin_file_and_path_traversal_guard` | covered | core/convert tests |
| `pivot_and_smoothing_settings_apply_on_conversion` | covered | Blood test: core/convert/convert:pivot and smoothing settings apply on conversion |
| `error_paths_report_clear_diagnostics` | covered | Blood test: core/convert/convert:error paths report clear diagnostics |
| `usdz_64_byte_alignment_and_usda_xforms` | covered | Blood test: core/convert/convert:USDZ payload is stored and 64-byte aligned, USDA transforms apply |
| `pure_rust_fbx_binary_v7400_and_ascii_import` | covered | core/convert tests |
| `vox_roundtrip_and_dxf_svg_2d_3d_roundtrips_and_ascii_stl_ply` | covered | core/convert tests |
| `polish_edge_cases_wrl_group_usd_xform_dxf_bulge_svg_arc_transform_and_multicolor_vox` | covered | core/convert tests |
| `importers_weld_equal_positions_in_first_seen_order` | covered | Blood test: core/convert/formats:importers weld equal positions in first seen order |

### sculta-core/tests/vertex_colors.rs

| Test | Status | Where or why |
|---|---|---|
| `vcolor_height_gradient_and_glb_color0_roundtrip` | covered | core/ops/vcolor tests |
| `vcolor_toon_steps_and_ao_directional_shading` | covered | core/ops/vcolor tests |
| `vcolor_selective_faces_and_multiply_layering` | covered | core/ops/vcolor tests |
| `scene_glb_exports_color0_only_for_colored_parts` | covered | core/ops/vcolor tests |
| `booleans_keep_and_interpolate_vertex_colors` | covered | core/ops/vcolor tests |
| `box_booleans_interpolate_split_faces_and_inserted_edge_corners` | covered | core/ops/vcolor tests |
| `a_painted_tool_keeps_its_own_colors_through_a_boolean` | covered | core/ops/vcolor tests |
| `coplanar_faces_of_two_painted_parts_keep_their_own_colors` | covered | core/ops/vcolor tests |
| `mirror_of_overlapping_halves_keeps_vertex_colors` | covered | core/ops/vcolor tests |
| `decimate_keeps_vertex_colors` | covered | core/ops/vcolor tests |
| `vcolor_validation_errors` | covered | core/ops/vcolor tests |
| `translucent_vcolor_emits_alpha_mode_blend_in_part_and_scene_glb` | covered | core/export: coloured meshes, lang/glb |

### sculta-core/tests/wave2a_core_apis.rs

| Test | Status | Where or why |
|---|---|---|
| `scaled_normal_stays_perpendicular` | covered | Blood test: core/mesh_api:scaled normal stays perpendicular |
| `glb_triangles_keep_file_order_and_corner_uvs` | covered | lang/glb and core/import |
| `glb_by_corner_never_shares_vertices_between_faces` | covered | lang/glb and core/import |
| `boolean_carries_uvs_and_corner_samples` | covered | Blood test: core/boolean/corner_map:a boolean carries UVs and corner samples |
| `boolean_with_uvs_accepts_fanned_faces` | covered | core/boolean/corner_map |
| `boolean_returns_untouched_quads_whole` | covered | core/boolean/corner_map |
| `issue_836_hlr_step_and_inplace_boolean_smoke` | covered | core/render/blueprint, core/step_brep |

### sculta-core/tests/wave2b_bevel_apis.rs

| Test | Status | Where or why |
|---|---|---|
| `box_layout_is_what_these_tests_assume` | covered | core/bevel_pro tests |
| `edge_bevel_clamps_to_just_short_of_contact` | covered | Blood test: core/bevel_pro/bevel_pro:an edge bevel shrinks to just short of contact |
| `vertex_cuts_clamp_to_just_short_of_contact` | covered | Blood test: core/bevel_pro/bevel_pro:vertex cuts shrink to just short of contact |
| `strip_quads_take_the_nearer_face_and_stop_charts_at_a_seam` | covered | Blood test: core/bevel_pro/bevel_pro:strip quads take the nearer face and stop charts at a seam |
| `middle_strip_quad_spans_both_faces_of_a_continuous_edge` | covered | Blood test: core/bevel_pro/bevel_pro:the middle quad of a strip spans both faces of a continuous edge |
| `corner_uvs_merge_within_one_island_only` | covered | Blood test: core/bevel_pro/bevel_pro:corner UVs merge within one island only |
| `seam_mask_spreads_along_connected_edges` | covered | core/bevel_pro tests |
| `junction_patch_takes_sector_materials` | covered | core/bevel_pro tests |
| `junction_samples_of_one_polygon` | covered | core/bevel_pro tests |
| `junction_samples_agree_with_the_emitted_materials` | covered | core/bevel_pro tests |
| `junction_vertices_lie_on_the_superellipsoid` | covered | core/bevel_pro tests |
| `junctions_are_solid_for_every_profile` | covered | core/bevel_pro tests |
| `single_vertex_cut_samples_one_chart` | covered | core/bevel_pro tests |
| `profiled_vertex_cut_reports_its_sources` | covered | core/bevel_pro tests |
| `vertex_cut_patches_have_the_expected_size` | covered | core/bevel_pro tests |
| `vertex_cuts_are_solid_for_every_profile` | covered | Blood test: core/bevel_pro/bevel_pro:vertex cuts are solid for every profile |

### sculta-core/tests/wave2c_core_apis.rs

| Test | Status | Where or why |
|---|---|---|
| `corner_samples_blend_attributes_and_normals` | covered | Blood test: core/boolean/corner_map:corner samples blend values and normals |
| `directed_face_index_hands_out_unique_loops_once` | covered | core/mesh_api, core/uv, core/influence |
| `directed_face_index_shift_maps_corners` | covered | core/mesh_api, core/uv, core/influence |
| `surface_report_counts_edge_and_fan_defects` | covered | Blood test: core/mesh_api:surface report counts edge and fan defects |
| `indexed_islands_split_at_cuts_and_uv_gaps` | covered | core/mesh_api, core/uv, core/influence |
| `soft_weights_follow_edges_or_space` | covered | core/mesh_api, core/uv, core/influence |
| `smoothed_positions_use_the_original_neighbours` | covered | Blood test: core/mesh_api:smoothed positions use the original neighbours |
| `sharp_box_grid_keeps_the_box_exact` | covered | Blood test: core/box_grid:sharp grid keeps the box exact |
| `split_edge_fans_detaches_a_ringed_face` | covered | Blood test: core/mesh_api:split edge fans detaches a ringed face and weld selected puts it back |
| `weld_selected_undoes_a_split` | covered | core/mesh_api, core/uv, core/influence |
| `symmetric_positions_blend_a_mirror_pair` | covered | Blood test: core/mesh_api:symmetric positions blend a mirror pair |
| `planar_face_positions_flatten_a_warped_quad` | covered | Blood test: core/mesh_api:planar face positions flatten a warped quad |

### sculta-core/tests/wave2d_core_apis.rs

| Test | Status | Where or why |
|---|---|---|
| `extrusion_walls_unfold_from_the_cap` | ported | src/core/mesh_edit_tests.blood |
| `individual_inset_treats_neighbours_separately` | covered | core/ops/inset |
| `quad_ring_cut_adds_loops_around_a_box` | covered | core/quad_ring |
| `bridge_joins_two_boxes` | covered | core/bridge |
| `short_edge_dissolves_into_its_near_end` | ported | src/core/mesh_edit_tests.blood |
| `bisect_edges_adds_midpoints_to_both_faces` | ported | src/core/mesh_edit_tests.blood |
| `unsubdivide_plan_recovers_the_original_box` | ported | src/core/mesh_edit_tests.blood |

### sculta-fem/tests/fem_tests.rs

| Test | Status | Where or why |
|---|---|---|
| `cantilever_beam_matches_euler_bernoulli_and_safety_factor` | covered | Blood test: fem/fem:cantilever beam matches Euler-Bernoulli and the safety factor |
| `axial_bar_tension_matches_exact_formula` | covered | fem: bar in tension |
| `load_on_a_detached_piece_never_passes` | covered | Blood test: fem/fem:a load on a detached piece never passes |
| `a_strong_but_flexible_beam_fails_on_displacement` | covered | Blood test: fem/fem:a strong but flexible beam fails on displacement |
| `default_displacement_limit_follows_the_mm_scale` | covered | Blood test: fem/fem:the default displacement limit follows the millimetre scale |
| `light_loads_converge_and_scale_linearly` | covered | Blood test: fem/fem:light loads converge and scale linearly |
| `invalid_displacement_limits_are_rejected` | covered | Blood test: fem/fem:invalid displacement limits are rejected |
| `thin_beams_match_bending_theory_on_default_and_coarse_grids` | covered | Blood test: fem/fem:thin beams match bending theory on default and coarse grids |
| `a_part_too_weak_in_bending_fails_on_safety_factor` | covered | Blood test: fem/fem:a part too weak in bending fails on safety factor |

### sculta-lang/src/lib.rs

| Test | Status | Where or why |
|---|---|---|
| `test_unknown_kwargs_and_clamp_warnings` | covered | golden scripts recorded from this test (5) |
| `units_statement_reaches_scene_text_and_exports` | covered | golden scripts recorded from this test (2) |
| `units_default_to_metres_and_failures_keep_them` | covered | golden scripts recorded from this test (4) |
| `test_multi_segment_general_and_seam_bevel` | covered | golden scripts recorded from this test (4) |
| `test_deform_curve_positional_axis` | covered | golden scripts recorded from this test (1) |
| `test_features_query_in_pipe` | covered | golden scripts recorded from this test (4) |
| `test_topic_usage_hints_on_error_and_spec_discovery` | covered | golden scripts recorded from this test (5) |
| `test_documented_limits_and_actionable_limit_errors` | covered | golden scripts recorded from this test (4) |

### sculta-lang/src/pipeline.rs

| Test | Status | Where or why |
|---|---|---|
| `byte_tokenizer_utf8_strings_and_lexical_macro_locals_shadow_cleanly` | covered | golden scripts recorded from this test (2) |
| `cyl_fast_path_scalar_to_mesh_shadowing_and_pos_pool_recycling` | covered | golden scripts recorded from this test (7) |

### sculta-lang/src/repair.rs

| Test | Status | Where or why |
|---|---|---|
| `rewrites_are_targeted` | covered | golden scripts recorded from this test (23) |
| `helpers` | covered | golden scripts recorded from this test (1) |

### sculta-lang/tests/analytic_clearance.rs

| Test | Status | Where or why |
|---|---|---|
| `sculta_pipe_analytic_clearance_is_opt_in_and_reports_source` | covered | golden scripts recorded from this test (1) |

### sculta-lang/tests/audit_regressions.rs

| Test | Status | Where or why |
|---|---|---|
| `glb_import_respects_a_scene_without_mesh_instances` | ported | tests/golden/scripts/port_glb_no_instances, port_glb_other_scene |
| `uv_unwrap_terminates_for_over_400_charts_and_nan_margin` | covered | golden scripts recorded from this test (1) |
| `glb_cyclic_and_diamond_dag_return_err_quickly` | ported | tests/golden/scripts/port_glb_cycle, port_glb_diamond |
| `glb_overflow_and_obj_isize_min_return_clean_err` | ported | tests/golden/scripts/port_glb_offset_overflow, port_obj_smallest_index |
| `glb_import_ignores_base_color_alpha_for_opaque_materials` | ported | tests/golden/scripts/port_glb_opaque_alpha, port_glb_blend_alpha |
| `remesh_voxel_handles_huge_and_infinite_voxel_size` | covered | golden scripts recorded from this test (1) |
| `lexer_handles_many_newlines_in_linear_time` | n/a | time limit on the Rust lexer |
| `mid_expression_max_faces_enforced_on_subsurf_and_array` | covered | golden scripts recorded from this test (3) |
| `clearance_micro_scale_disjoint_boxes_not_false_positive` | covered | core/spatial, core/boolean/soundness |
| `flip_winding_extrude_invariants_and_glb_json_escaping` | covered | core/ops and lang/glb tests |
| `eval_script_transaction_atomicity_and_parser_vars_sync` | covered | golden scripts recorded from this test (8) |
| `insert_asset_overwrite_at_capacity_does_not_evict` | covered | core/scene/import: 32 attached files are kept |
| `remesh_voxel_unions_overlapping_shells_without_xor_cavity` | covered | core/remesh, core/scene/parts |
| `decimate_mesh_preserves_4_tri_tetrahedron_component` | covered | core/remesh: decimate |
| `inset_and_bevel_preserve_materials_and_weld_syncs_uvs` | covered | core/ops/inset and issues_bevel: materials kept |
| `remove_part_keeps_last_modified_on_remaining_part_and_step_triangulates_nonplanar_quads` | covered | golden scripts recorded from this test (1) |
| `issue_83_subsurf_levels_and_bevel_width_emit_clamp_warnings` | covered | golden scripts recorded from this test (7) |
| `vertical_bevel_reaches_half_the_shortest_footprint_edge` | covered | golden scripts recorded from this test (2) |
| `reserved_constant_assignment_rejected_and_bare_selector_last_assignment_diagnosed` | covered | golden scripts recorded from this test (2) |
| `issue_80_subsurfed_loft_add_cone_left_and_right_valid_solids` | covered | golden scripts recorded from this test (2) |
| `issue_116_lattice_mast_crossing_box_and_tube_beams` | gap | a lattice mast of crossing beams: no Blood test (boolean kernel) |
| `glb_materials_use_the_gltf_defaults_for_omitted_pbr_factors` | ported | tests/golden/scripts/port_glb_default_material |
| `issue_127_hollow_sphere_two_far_apart_cuts_stay_watertight` | covered | golden scripts recorded from this test (2) |
| `issue_129_bevel_outer_rim_on_holed_and_stepped_discs` | covered | golden scripts recorded from this test (1) |
| `issue_130_remesh_sphere_nurbs_tube_union_watertight_across_voxel_sizes` | ported | tests/golden/scripts/port_remesh_flask_* |
| `step_preserves_solid_and_void_shell_topology` | covered | Blood test: lang/glb:step: solids and voids keep their shells |
| `beveled_plate_keeps_the_bore_material_in_glb` | covered | Blood test: lang/glb:glb: a bore keeps its own material through a bevel and a round trip |
| `rim_bevel_preserves_a_material_boundary_inside_a_flat_cap` | covered | golden scripts recorded from this test (1) |
| `gpu_instance_rotation_uses_accessor_stride_and_parent_transform` | ported | tests/golden/scripts/port_glb_parent_transform (node transforms; GPU instance strides are not covered) |
| `default_part_follows_surviving_assignments_across_history` | covered | Blood test: lang/state:state: the default part is the last one still assigned |
| `one_undo_per_eval_even_with_scripted_rollbacks` | covered | Blood test: lang/state:state: one undo per eval, also after rollbacks in a script |
| `load_scene_keeps_the_group_parents_of_each_part` | covered | golden scripts recorded from this test (4) |
| `load_scene_frames_preserves_local_axes_after_world_edit` | covered | Blood test: lang/glb:glb: kept frames survive an edit in world space, others than rigid one |
| `load_scene_frames_combine_a_world_pivot_with_imported_axes` | covered | Blood test: lang/glb:glb: a world pivot combines with imported axes and can be taken back |

### sculta-lang/tests/bare_axis_name.rs

| Test | Status | Where or why |
|---|---|---|
| `a_bare_axis_name_where_a_number_goes_says_it_is_the_axis_name` | covered | golden scripts recorded from this test (4) |
| `a_defined_axis_letter_and_other_wrong_types_keep_their_behaviour` | covered | golden scripts recorded from this test (4) |

### sculta-lang/tests/bare_mesh_expr.rs

| Test | Status | Where or why |
|---|---|---|
| `a_lone_bare_mesh_becomes_result` | covered | Blood test: lang/session:a lone bare mesh becomes result |
| `a_bare_mesh_next_to_a_part_is_refused_with_the_repair` | covered | Blood test: lang/session:a bare mesh next to a part is refused with the repair |
| `a_bare_mesh_list_is_refused_with_and_without_parts` | covered | golden scripts recorded from this test (1) |
| `statements_that_build_nothing_stay_legal_after_parts_exist` | covered | Blood test: lang/session:statements that build nothing stay legal after parts exist |

### sculta-lang/tests/batch5_features.rs

| Test | Status | Where or why |
|---|---|---|
| `issue_806_include_files_macros_overrides_and_sandbox` | covered | golden scripts recorded from this test (8) |
| `issue_782_nested_comprehensions_and_list_indexing` | covered | golden scripts recorded from this test (1) |
| `issue_772_mat_select_faces_by_slope` | covered | golden scripts recorded from this test (2) |
| `issue_781_loft_smooth_pchip_and_spline_interpolation` | covered | golden scripts recorded from this test (1) |
| `issue_793_zero_depth_planar_imprint_curves_and_text` | covered | golden scripts recorded from this test (1) |

### sculta-lang/tests/bevel_materials.rs

| Test | Status | Where or why |
|---|---|---|
| `issue_173_vertical_bevel_keeps_per_face_materials` | covered | golden scripts recorded from this test (1) |

### sculta-lang/tests/bevel_open_surface.rs

| Test | Status | Where or why |
|---|---|---|
| `bevel_never_opens_a_closed_solid` | covered | Blood test: core/ops/issues_bevel:a bevel never opens a closed solid |

### sculta-lang/tests/bevel_self_intersection.rs

| Test | Status | Where or why |
|---|---|---|
| `issue_241_squeezed_bevel_reports_folded_faces` | covered | golden scripts recorded from this test (3) |

### sculta-lang/tests/boolean_contacts.rs

| Test | Status | Where or why |
|---|---|---|
| `strict_unions_preserve_point_and_edge_contacts` | covered | golden scripts recorded from this test (3) |

### sculta-lang/tests/cold_start_ergonomics.rs

| Test | Status | Where or why |
|---|---|---|
| `double_slash_floors_like_python` | covered | lang/maths and lang/token |
| `double_slash_starts_no_comment` | covered | golden scripts recorded from this test (1) |
| `plus_joins_two_lists_and_nothing_else` | covered | golden scripts recorded from this test (3) |
| `comprehensions_loop_over_any_list` | covered | golden scripts recorded from this test (4) |
| `comprehension_names_unpack_tuples` | covered | golden scripts recorded from this test (6) |
| `a_for_statement_is_pointed_to_the_comprehension` | covered | golden scripts recorded from this test (3) |
| `the_language_card_and_grammar_teach_the_same_forms` | covered | lang/script: the grammar file and the built-in text are the same |

### sculta-lang/tests/conditionals_and_shear.rs

| Test | Status | Where or why |
|---|---|---|
| `comparisons_and_boolean_logic_work_and_short_circuit` | covered | lang/maths: exact values |
| `conditional_expressions_support_pipes_chaining_macros_and_lazy_branches` | covered | golden scripts recorded from this test (4) |
| `filtered_list_comprehensions_work_with_ranges_lists_unpacking_and_multiple_ifs` | covered | golden scripts recorded from this test (4) |
| `deform_shear_leans_geometry_preserving_volume_and_base` | covered | golden scripts recorded from this test (7) |
| `lean_tilt_skew_shear_and_deform_modes_give_actionable_hints` | covered | golden scripts recorded from this test (2) |

### sculta-lang/tests/empty_result_warning.rs

| Test | Status | Where or why |
|---|---|---|
| `issue_242_empty_result_is_explained` | covered | Blood test: lang/state:state: empty and open results say what is wrong in both modes |
| `open_part_warning_gives_the_bad_edges_strict_mode_names` | covered | Blood test: lang/state:state: empty and open results say what is wrong in both modes |

### sculta-lang/tests/ergonomics_scent.rs

| Test | Status | Where or why |
|---|---|---|
| `scene_cached_invariants_preserve_parity_across_tx_and_avoid_recomputation` | covered | golden scripts recorded from this test (2) |
| `observe_prints_err_header_for_invalid_open_mesh_in_non_strict_scene` | covered | core/scene/observe |
| `unknown_checkpoint_lists_available_tags_when_non_empty` | covered | golden scripts recorded from this test (1) |
| `undo_with_nothing_to_undo_says_it_reverts_a_whole_eval` | covered | Blood test: lang/state:state: the way back is named when there is none |
| `pipeline_readable_tokens_named_queries_line_numbers_and_fast_disjoint_at_batch` | covered | golden scripts recorded from this test (6) |
| `issue_395_diagnostics_identify_the_part_parameter_and_scope` | covered | golden scripts recorded from this test (3) |

### sculta-lang/tests/error_fixes.rs

| Test | Status | Where or why |
|---|---|---|
| `foreign_idioms_get_a_working_corrected_line` | covered | Blood test: lang/repair:idioms of other tools get a working corrected line |
| `fixes_continue_down_the_script_and_report_what_remains` | covered | Blood test: lang/repair:fixes continue down the script and report what remains |
| `no_fix_without_verification_and_hints_for_blocks` | covered | Blood test: lang/repair:no fix is shown without a check, blocks get a hint |
| `repair_does_not_touch_the_scene_or_working_scripts` | covered | Blood test: lang/repair:repair leaves the scene as it was |
| `issue_902_repair_verifies_hints_without_filesystem_imports` | covered | golden scripts recorded from this test (1) |

### sculta-lang/tests/eval_history.rs

| Test | Status | Where or why |
|---|---|---|
| `undo_then_edit_restores_the_entire_pre_eval_history` | covered | Blood test: lang/session:undo then edit restores the whole history before the eval |
| `queries_and_checkpoints_keep_the_last_edit_undoable` | covered | Blood test: lang/session:queries and checkpoints keep the last edit undoable |
| `multiple_undos_without_an_edit_do_not_create_another_frame` | covered | Blood test: lang/session:undos without an edit make no other frame |
| `settings_and_scalars_changed_after_undo_count_as_edits` | covered | Blood test: lang/session:settings and scalars changed after undo count as edits |

### sculta-lang/tests/export_pivot_smooth.rs

| Test | Status | Where or why |
|---|---|---|
| `default_export_keeps_world_space_vertices_and_no_translation` | covered | golden scripts recorded from this test (1) |
| `scene_pivot_base_moves_node_origin_to_bottom_centre_without_moving_the_part` | covered | golden scripts recorded from this test (1) |
| `part_pivot_overrides_scene_default_and_point_pivot_is_a_hinge` | covered | golden scripts recorded from this test (1) |
| `single_part_export_honours_pivot_and_units` | covered | golden scripts recorded from this test (1) |
| `scene_smooth_default_applies_to_untouched_parts_only` | covered | golden scripts recorded from this test (3) |
| `bare_flat_makes_untouched_parts_flat_but_not_explicitly_smoothed_ones` | covered | golden scripts recorded from this test (1) |
| `export_settings_roll_back_with_the_scene` | covered | Blood test: lang/glb:glb: export settings roll back with the scene |
| `pivot_errors_are_clear` | covered | Blood test: lang/glb:glb: export settings roll back with the scene |
| `glb_carries_provenance_and_per_node_qa_extras` | covered | golden scripts recorded from this test (1) |

### sculta-lang/tests/expression_maths.rs

| Test | Status | Where or why |
|---|---|---|
| `percent_is_the_floored_remainder_with_the_sign_of_the_divisor` | covered | lang/maths and lang/token |
| `percent_binds_like_multiply_and_divide_from_the_left` | covered | lang/maths and lang/token |
| `percent_by_zero_is_an_arithmetic_error` | covered | Blood test: lang/maths:expression errors read like the reference |
| `percent_works_on_numbers_only` | covered | Blood test: lang/maths:expression errors read like the reference |
| `a_stray_percent_is_a_clear_syntax_error` | covered | Blood test: lang/maths:expression errors read like the reference |
| `percent_by_tiny_or_huge_numbers_is_an_exact_value` | covered | Blood test: lang/maths:expressions have the exact value of the reference |
| `percent_inside_strings_and_comments_is_still_text` | covered | golden scripts recorded from this test (1) |
| `floor_ceil_and_round_give_whole_numbers` | covered | Blood test: lang/maths:expressions have the exact value of the reference |
| `round_takes_halves_away_from_zero` | covered | Blood test: lang/maths:expressions have the exact value of the reference |
| `a_zero_result_is_never_negative_zero` | covered | Blood test: lang/maths:expressions have the exact value of the reference |
| `min_and_max_take_two_or_more_numbers` | covered | Blood test: lang/maths:expressions have the exact value of the reference |
| `min_and_max_name_themselves_when_given_fewer_than_two` | covered | Blood test: lang/maths:expression errors read like the reference |
| `min_and_max_are_still_selector_keywords_when_bare` | covered | golden scripts recorded from this test (1) |
| `clamp_holds_a_value_inside_its_range` | covered | Blood test: lang/maths:expressions have the exact value of the reference |
| `clamp_rejects_lo_above_hi` | covered | Blood test: lang/maths:expression errors read like the reference |
| `pow_raises_and_rejects_non_finite_results` | covered | golden scripts recorded from this test (8) |
| `non_finite_literals_and_results_leave_earlier_scalars_intact` | covered | golden scripts recorded from this test (10) |
| `a_3_by_4_grid_from_one_comprehension` | covered | golden scripts recorded from this test (2) |
| `new_function_names_stay_usable_as_variables_and_parts_like_sqrt` | covered | golden scripts recorded from this test (3) |
| `a_part_named_floor_and_a_call_to_floor_share_a_script` | covered | golden scripts recorded from this test (1) |
| `argument_errors_read_like_sqrt` | covered | Blood test: lang/maths:expression errors read like the reference |
| `rand_matches_the_reference_values_exactly` | covered | lang/maths and lang/token |
| `rand_takes_whole_numbers_from_minus_to_plus_2_pow_32_only` | covered | golden scripts recorded from this test (13) |
| `rand_seed_defaults_to_zero_and_can_be_named` | covered | golden scripts recorded from this test (7) |
| `rand_stays_in_the_unit_interval_and_differs_between_seeds` | covered | lang/maths and lang/token |
| `rand_does_not_depend_on_call_order` | covered | golden scripts recorded from this test (2) |
| `a_rand_scatter_gives_the_same_scene_every_time` | covered | golden scripts recorded from this test (1) |
| `rand_is_reserved_and_checks_its_arguments_like_its_neighbours` | covered | golden scripts recorded from this test (6) |
| `string_plus_joins_strings_and_numbers` | covered | golden scripts recorded from this test (3) |
| `the_grammar_accepts_percent_and_the_new_calls` | covered | lang/script: grammar file |
| `len_and_sum_read_one_list` | covered | golden scripts recorded from this test (5) |
| `len_and_sum_refuse_anything_but_one_list` | covered | golden scripts recorded from this test (1) |
| `string_joins_share_a_budget_across_statements` | ported | tests/golden/scripts/port_join_budget |
| `range_limit_error_points_at_the_split` | covered | golden scripts recorded from this test (2) |
| `boolean_limit_counts_every_tool_in_each_placement` | ported | tests/golden/scripts/port_boolean_limit_* |

### sculta-lang/tests/fuzz_expressiveness.rs

| Test | Status | Where or why |
|---|---|---|
| `fuzz_200_random_gears_watertight_and_non_self_intersecting` | covered | core/primitives/shapes: gears, golden scripts |
| `fuzz_50_random_meshing_gear_pairs_positive_clearance` | covered | core/primitives/shapes: gears, golden scripts |
| `fuzz_500_adversarial_parser_macros_comprehensions_and_scalar_tx` | covered | golden scripts recorded from this test (2) |

### sculta-lang/tests/fuzz_new_features.rs

| Test | Status | Where or why |
|---|---|---|
| `fuzz_60_sketch2d_chains_fillet_chamfer_offset_and_booleans` | covered | dev/fuzz, core/repair, core/render, lang/state, lang/lint |
| `fuzz_40_repair_mesh_heals_corrupted_meshes_without_panics` | covered | dev/fuzz, core/repair, core/render, lang/state, lang/lint |
| `fuzz_40_diagnostic_render_modes_across_scales_shapes_and_views` | covered | dev/fuzz, core/repair, core/render, lang/state, lang/lint |
| `fuzz_30_pipe_assert_kinematics_and_stdlib_macros` | covered | dev/fuzz, core/repair, core/render, lang/state, lang/lint |
| `fuzz_invalid_inputs_return_clean_errors_without_panics` | covered | golden scripts recorded from this test (11) |
| `fuzz_120_map_surface_project_wrap_radial_watertight_and_finite` | covered | golden scripts recorded from this test (5) |
| `fuzz_100_per_corner_fillet2d_and_extrude2d_planes` | covered | dev/fuzz, core/repair, core/render, lang/state, lang/lint |
| `fuzz_80_pbr_studio_render_and_iso_ground_shadow` | covered | dev/fuzz, core/repair, core/render, lang/state, lang/lint |
| `fuzz_60_visual_lint_profile_and_compact_fresh_diff` | covered | dev/fuzz, core/repair, core/render, lang/state, lang/lint |

### sculta-lang/tests/gbnf_grammar.rs

| Test | Status | Where or why |
|---|---|---|
| `the_grammar_accepts_every_script_in_the_repository` | n/a | needs a GBNF engine to parse scripts with the grammar; there is none in Blood. The grammar text is unchanged from Rust, see gaps in the report |
| `the_grammar_refuses_the_invalid_syntax_fixture_where_it_breaks` | n/a | needs a GBNF engine to parse scripts with the grammar; there is none in Blood. The grammar text is unchanged from Rust, see gaps in the report |
| `grammar_and_parser_agree_on_comments_strings_and_comprehensions` | covered | golden scripts recorded from this test (11) |

### sculta-lang/tests/group_pivot.rs

| Test | Status | Where or why |
|---|---|---|
| `nested_pivots_include_later_descendants_and_keep_part_origins` | covered | Blood test: lang/glb:glb: nested group pivots include later descendants and keep part origi |
| `group_center_preserves_shared_mesh_placements` | covered | Blood test: lang/glb:glb: a group pivot keeps the placements of a shared mesh |
| `transformed_instances_rotate_about_the_group_in_both_profiles` | covered | golden scripts recorded from this test (1) |
| `origin_is_compatible_and_invalid_edits_roll_back` | covered | Blood test: lang/glb:glb: the origin pivot changes nothing and refused group edits leave th |
| `mapping_world_vertices_preserves_group_pivot_settings` | covered | Blood test: lang/glb:glb: mapping the vertices of a scene keeps its group pivots |

### sculta-lang/tests/icosphere.rs

| Test | Status | Where or why |
|---|---|---|
| `each_level_splits_every_face_in_four_and_stays_on_the_sphere` | covered | core/primitives/ported: icosphere |
| `placement_only_moves_the_ball_and_reruns_agree` | covered | golden scripts recorded from this test (1) |
| `bad_arguments_say_what_is_accepted` | covered | core/primitives/ported: icosphere |
| `compact_makes_the_same_ball_and_keeps_it_when_a_later_one_is_refused` | covered | core/primitives/ported: icosphere |

### sculta-lang/tests/issue_167_and_822.rs

| Test | Status | Where or why |
|---|---|---|
| `issue_167_uv_and_vcolor_inline_lambdas_and_def_refs` | covered | golden scripts recorded from this test (1) |
| `issue_167_box_uv_atlas_strip_along_grain_axis` | covered | golden scripts recorded from this test (1) |
| `issue_167_single_sided_open_sheet_non_strict_and_rejected_in_strict` | covered | golden scripts recorded from this test (2) |
| `issue_167_raised_script_limits_allow_large_panel_globe` | covered | golden scripts recorded from this test (1) |
| `issue_822_per_part_smooth_and_flat_shading_gaps_closed` | covered | golden scripts recorded from this test (1) |

### sculta-lang/tests/lane1_core_features.rs

| Test | Status | Where or why |
|---|---|---|
| `issue_465_heightfield_csv_json_and_sandbox` | covered | golden scripts recorded from this test (2) |
| `issue_466_internal_bevel_and_worm_gears` | covered | golden scripts recorded from this test (1) |
| `issue_471_mat_texture_and_emissive_glb_roundtrip` | covered | golden scripts recorded from this test (1) |
| `issue_386_truetype_text3d_and_cff_rejection` | covered | golden scripts recorded from this test (2) |
| `issue_779_offset_and_conform_surface_detail` | covered | golden scripts recorded from this test (1) |
| `issue_338_vector_pdf_blueprint_export` | covered | golden scripts recorded from this test (1) |
| `issue_167_box_uv_atlas_subrect` | covered | golden scripts recorded from this test (1) |

### sculta-lang/tests/lane2_core_modeling.rs

| Test | Status | Where or why |
|---|---|---|
| `test_issue_354_convex_hull_parts_and_points` | covered | golden scripts recorded from this test (1) |
| `test_issue_340_revolve_spline_and_bspline_profiles` | covered | golden scripts recorded from this test (1) |
| `test_issue_247_pipe_slicing_ternary_bool_and_math_helpers` | covered | golden scripts recorded from this test (1) |
| `test_issue_780_2d_profile_helpers` | covered | golden scripts recorded from this test (1) |
| `test_issue_759_weighted_nurbs_surface` | covered | golden scripts recorded from this test (1) |
| `test_issue_466_helical_gear_pair` | covered | golden scripts recorded from this test (1) |

### sculta-lang/tests/lane3_geometry_bugs.rs

| Test | Status | Where or why |
|---|---|---|
| `test_issue_161_reflected_loft_cut_is_watertight_and_volume_symmetric` | covered | golden scripts recorded from this test (1) |
| `test_issue_783_strict_boolean_approximate_reports_operands_and_fix` | covered | golden scripts recorded from this test (1) |
| `test_issue_223_decimate_preserves_watertightness` | covered | golden scripts recorded from this test (1) |
| `test_issue_224_hollow_stadium_bowl_revolve` | covered | golden scripts recorded from this test (1) |
| `test_issue_225_curved_stadium_assembly_union_watertight` | covered | golden scripts recorded from this test (1) |

### sculta-lang/tests/lane3_glb_uv_render.rs

| Test | Status | Where or why |
|---|---|---|
| `test_issue_67_box_uv_world_scale_projection` | covered | golden scripts recorded from this test (1) |
| `test_issue_68_non_boolean_multi_material_merge` | covered | golden scripts recorded from this test (1) |
| `test_issue_822_ellipsoid_capsule_and_smooth_spans` | covered | golden scripts recorded from this test (1) |
| `test_issue_472_gltf_camera_and_punctual_lights` | covered | golden scripts recorded from this test (1) |
| `test_issue_473_compressed_glb_clear_error` | ported | tests/golden/scripts/port_glb_required_0 |

### sculta-lang/tests/lane3_polish.rs

| Test | Status | Where or why |
|---|---|---|
| `issue_463_and_771_noise_expr_deform_noise_and_scatter` | covered | golden scripts recorded from this test (1) |
| `issue_464_vcolor_height_ramp_and_validation` | covered | golden scripts recorded from this test (5) |
| `issue_458_and_396_lint_intents_and_union_false_instancing` | covered | golden scripts recorded from this test (2) |
| `issue_760_and_761_power_op_text3d_punctuation_latin1_and_clamp_warnings` | covered | golden scripts recorded from this test (3) |

### sculta-lang/tests/lang_expressiveness.rs

| Test | Status | Where or why |
|---|---|---|
| `test_trig_tan_atan_atan2` | covered | golden scripts recorded from this test (4) |
| `test_underscore_local_mesh_vars_not_in_scene` | covered | golden scripts recorded from this test (1) |
| `test_list_comprehensions_in_at_and_extrude2d` | covered | golden scripts recorded from this test (5) |
| `at_count_over_the_cap_points_to_inst_which_places_the_same_copies` | covered | golden scripts recorded from this test (1) |
| `test_parametric_def_macros` | covered | golden scripts recorded from this test (6) |
| `issue_280_subdivided_gear_hub_booleans_stay_closed` | covered | golden scripts recorded from this test (2) |
| `test_gear_standalone_bore_and_features` | covered | golden scripts recorded from this test (3) |
| `test_two_meshing_gears_positive_clearance_and_exact_diameters` | covered | golden scripts recorded from this test (1) |
| `test_gear_edge_cases_and_validation` | covered | golden scripts recorded from this test (10) |
| `test_scalar_persistence_across_eval_and_rollback` | covered | golden scripts recorded from this test (3) |
| `test_spec_smooth_hollow_loft_and_draped_poncho_sheet` | covered | golden scripts recorded from this test (4) |
| `test_scene_hierarchy_instancing_automatic_dedup_and_gpu_instancing` | covered | golden scripts recorded from this test (4) |
| `an_instance_member_and_a_part_cannot_share_a_node_name` | covered | Blood test: lang/state:state: a part and an instance cannot share a node name |
| `instance_names_match_exactly_and_replacing_a_set_is_allowed` | covered | golden scripts recorded from this test (2) |
| `gpu_batch_round_trip_preserves_each_world_space_box` | covered | golden scripts recorded from this test (1) |
| `inst_rejects_only_ambiguous_triples_for_three_instances` | covered | Blood test: lang/state:state: a list of three scales for three instances is refused as ambigu |
| `test_mesh_list_acts_as_union` | covered | golden scripts recorded from this test (7) |
| `test_sphere_rings_low_poly` | covered | golden scripts recorded from this test (7) |
| `test_low_poly_torus_revolve_pipe` | covered | golden scripts recorded from this test (10) |
| `torus_tube_must_be_thinner_than_its_ring` | covered | golden scripts recorded from this test (4) |
| `test_load_warns_about_dropped_glb_features` | covered | golden scripts recorded from this test (2) |
| `test_per_corner_fillet2d_and_extrude2d_planes` | covered | golden scripts recorded from this test (1) |
| `test_multiline_plus_continuation` | covered | golden scripts recorded from this test (1) |
| `test_map_surface_project_wrap_and_radial` | covered | golden scripts recorded from this test (1) |
| `test_visual_lint_profile_and_compact_fresh_diff` | covered | golden scripts recorded from this test (1) |

### sculta-lang/tests/lint_critique.rs

| Test | Status | Where or why |
|---|---|---|
| `layer_a_lint_zero_false_positives_on_clean_solids_and_assemblies` | covered | golden scripts recorded from this test (7) |
| `layer_a_lint_detects_all_failure_modes` | covered | Blood test: lang/lint:lint: every kind of mistake is named |
| `explicit_placements_only_excuse_the_requested_copies` | covered | golden scripts recorded from this test (4) |
| `separate_pattern_copies_are_not_floating_but_stray_bodies_are` | covered | Blood test: lang/lint:lint: copies that were asked for do not float, stray bodies do |
| `sealed_cavities_are_not_floating_shells` | covered | golden scripts recorded from this test (6) |
| `contacts_cover_transformed_instances_and_large_assemblies` | covered | Blood test: lang/lint:lint: contacts reach instances and large scenes, and a full budget say |
| `an_exhausted_contact_budget_is_reported_with_the_number_skipped` | covered | golden scripts recorded from this test (2) |
| `gear_bore_fits_a_default_shaft_turned_with_the_gear` | covered | golden scripts recorded from this test (3) |
| `contact_tolerance_and_disjoint_reporting_are_opt_in` | covered | core/scene/lint: tolerance and separate parts |
| `dag_provenance_profiles_and_text3d_zero_false_positives` | covered | golden scripts recorded from this test (8) |
| `lint_of_an_empty_scene_says_nothing_was_checked` | covered | golden scripts recorded from this test (2) |

### sculta-lang/tests/merged_normals_and_taper_caps.rs

| Test | Status | Where or why |
|---|---|---|
| `merged_scene_preserves_per_part_smooth_and_flat_normals_regardless_of_name_order` | covered | golden scripts recorded from this test (2) |
| `uniform_policy_merged_scene_allocates_no_smooth_spans` | covered | golden scripts recorded from this test (1) |
| `tapered_sweep_and_tube_caps_are_watertight` | covered | golden scripts recorded from this test (1) |
| `pchip_scales_is_monotone_and_rejects_invalid_inputs` | covered | golden scripts recorded from this test (3) |

### sculta-lang/tests/modeling_gaps_pipe.rs

| Test | Status | Where or why |
|---|---|---|
| `test_pipe_2d_sketch_booleans_and_extrude_pipeline` | covered | golden scripts recorded from this test (1) |
| `test_pipe_2d_functional_offset_chamfer_union_intersect` | covered | golden scripts recorded from this test (1) |
| `test_pipe_declarative_assert_pass_and_fail_rollback` | covered | Blood test: lang/state:state: a failed assert takes the whole eval back |
| `test_pipe_smooth_sdf_booleans_and_repair` | covered | golden scripts recorded from this test (2) |

### sculta-lang/tests/obj_up_axis.rs

| Test | Status | Where or why |
|---|---|---|
| `issue_801_obj_load_yup_and_header_detection` | covered | golden scripts recorded from this test (1) |

### sculta-lang/tests/op_cache.rs

| Test | Status | Where or why |
|---|---|---|
| `repeats_and_edits_match_an_uncached_scene` | covered | Blood test: lang/session:a scene that remembers operations equals one that does not |
| `a_cache_that_keeps_running_full_changes_nothing` | covered | Blood test: lang/session:a cache that keeps running full changes nothing |
| `undo_notes_errors_and_lambdas_match_too` | covered | Blood test: lang/session:repair notes, errors and functions match with a cache too |

### sculta-lang/tests/operation_arguments.rs

| Test | Status | Where or why |
|---|---|---|
| `out_of_range_sizes_are_errors_and_the_limits_are_not` | covered | golden scripts recorded from this test (10) |
| `non_finite_sizes_fail_in_the_kernel_itself` | gap | non-finite sizes refused by every kernel operation: core/primitives checks boxes only |
| `a_named_list_of_meshes_is_reported_as_not_exported` | covered | golden scripts recorded from this test (5) |
| `colours_and_material_values_out_of_range_say_what_was_used` | covered | golden scripts recorded from this test (10) |
| `issue_765_text3d_warns_on_lowercase_and_stays_silent_on_uppercase` | covered | golden scripts recorded from this test (2) |
| `issue_775_pipe_extrude2d_rejects_invalid_holes` | covered | golden scripts recorded from this test (4) |
| `issue_832_thin_tilted_sheets_add_cleanly_under_strict` | covered | golden scripts recorded from this test (2) |

### sculta-lang/tests/phase1_quality_pipeline.rs

| Test | Status | Where or why |
|---|---|---|
| `test_multi_segment_boolean_seam_convex_and_concave_fillets` | covered | golden scripts recorded from this test (1) |
| `test_mikktspace_and_radial_spun_metal_gltf_tangents` | covered | golden scripts recorded from this test (1) |
| `test_decal_anchor_obb_transforms_and_gltf_extras` | covered | golden scripts recorded from this test (2) |
| `test_coplanar_boolean_cad_normals_and_exact_loft_corners` | covered | golden scripts recorded from this test (1) |

### sculta-lang/tests/point_tuple_element.rs

| Test | Status | Where or why |
|---|---|---|
| `a_point_tuple_names_the_element_that_is_not_a_number` | covered | golden scripts recorded from this test (5) |
| `a_list_of_points_keeps_its_behaviour` | covered | golden scripts recorded from this test (4) |

### sculta-lang/tests/revolve_ring_profile.rs

| Test | Status | Where or why |
|---|---|---|
| `open_profiles_away_from_the_axis_warn` | covered | golden scripts prim_revolve_*, core/primitives |
| `closing_the_profile_on_its_first_point_gives_the_ring` | covered | golden scripts recorded from this test (1) |
| `intended_fills_stay_quiet` | covered | golden scripts prim_revolve_*, core/primitives |
| `compact_dialect_warns_too` | ported | tests/golden/scripts/port_compact_rev_open |
| `scene_warns_for_translated_profile_after_removing_duplicates` | covered | golden scripts prim_revolve_* |

### sculta-lang/tests/shell_inside_out.rs

| Test | Status | Where or why |
|---|---|---|
| `shell_reports_an_inside_out_inner_wall` | covered | golden scripts recorded from this test (6) |

### sculta-lang/tests/sweep_upright_and_macro_pipe.rs

| Test | Status | Where or why |
|---|---|---|
| `sweep_up_keeps_stair_handrail_upright_while_default_stays_parallel_transport` | covered | golden scripts recorded from this test (2) |
| `sweep_up_keeps_asymmetric_kerb_top_above_base_and_supports_axis_shorthand_and_taper` | covered | golden scripts recorded from this test (1) |
| `sweep_up_rejects_parallel_segment_and_zero_vector` | covered | golden scripts recorded from this test (2) |
| `user_macros_work_as_pipeline_ops` | covered | golden scripts recorded from this test (1) |
| `macro_pipe_errors_and_unknown_ops_remain_clear` | covered | golden scripts recorded from this test (2) |

### sculta-lang/tests/thread_resolution.rs

| Test | Status | Where or why |
|---|---|---|
| `long_threads_keep_full_resolution` | covered | golden scripts recorded from this test (1) |

### sculta-lang/tests/tool_nudge_warning.rs

| Test | Status | Where or why |
|---|---|---|
| `a_shifted_union_is_refused_or_reported` | covered | golden scripts recorded from this test (1) |
| `exact_contacts_stay_silent_and_a_warning_names_its_line` | covered | golden scripts recorded from this test (1) |
| `every_way_to_write_the_union_is_covered` | covered | golden scripts recorded from this test (1) |
| `the_mark_follows_the_history_and_not_the_warnings` | covered | golden scripts recorded from this test (1) |
| `direct_parser_public_entries_enforce_strict_mode` | covered | core/boolean/nudge: only a permissive scene takes a shifted result |

### sculta-lang/tests/track1_fixes.rs

| Test | Status | Where or why |
|---|---|---|
| `issue_875_analytic_clearance_catches_blind_bore_penetration_and_contact` | covered | golden scripts recorded from this test (4) |
| `issue_877_rotated_cylinder_shallow_flat_survives_in_mesh_and_step` | ported | tests/golden/scripts/port_rotated_flat_step (mesh; the STEP text is checked by core/step_brep) |
| `issue_896_deform_curve_cuts_at_path_stations_and_honors_subdivs` | covered | golden scripts recorded from this test (1) |
| `issue_897_obj_export_writes_normals_and_uvs` | covered | core/export: OBJ normals |
| `issue_897_obj_export_honors_scene_smooth_and_flat_defaults` | covered | golden scripts recorded from this test (3) |
| `issue_879_extrude2d_preserves_circular_arcs_in_analytic_step` | covered | golden scripts recorded from this test (2) |

### sculta-lang/tests/track2_features.rs

| Test | Status | Where or why |
|---|---|---|
| `issue_898_bevel_superellipse_shape_in_sculta_pipe` | covered | golden scripts recorded from this test (1) |
| `issue_880_chord_tol_sets_circular_segs_and_reports_achieved_bound` | covered | golden scripts recorded from this test (3) |
| `issue_859_bevel_select_thread_major_length_and_cut_rot` | covered | golden scripts recorded from this test (1) |

### sculta-lang/tests/validation.rs

| Test | Status | Where or why |
|---|---|---|
| `errors_after_a_multiline_string_name_the_right_line` | ported | tests/golden/scripts/port_multiline_line_* |
| `pipe_reports_surplus_positional_arguments` | covered | golden scripts recorded from this test (14) |
| `pipe_deform_rejects_a_positional_argument_it_would_drop` | covered | golden scripts recorded from this test (11) |
| `pipe_valid_deform_argument_forms_still_shape_the_part` | covered | golden scripts recorded from this test (12) |
| `pipe_deform_refines_only_faces_that_cross_the_axis` | covered | golden scripts recorded from this test (1) |
| `pipe_rejects_a_second_expression_on_the_same_line` | covered | golden scripts recorded from this test (6) |
| `pipe_comments_start_with_hash` | covered | golden scripts recorded from this test (1) |
| `pipe_rejects_duplicate_keyword_arguments` | covered | golden scripts recorded from this test (3) |
| `pipe_valid_forms_from_the_spec_evaluate` | covered | golden scripts recorded from this test (27) |
| `pipe_mirror_and_align_reject_an_empty_axis` | covered | golden scripts recorded from this test (6) |
| `valid_mirror_and_align_axes_act_on_that_axis` | covered | golden scripts recorded from this test (10) |
| `pipe_camera_and_light_names_point_to_the_render_step` | covered | golden scripts recorded from this test (6) |
| `pipe_unknown_names_get_a_suggestion_and_a_verified_fix` | covered | golden scripts recorded from this test (9) |
| `pipe_load_of_a_step_file_names_the_sculta_cad_import` | covered | lang/state: a STEP file names the program that imports it |
| `sandbox_step_load_points_to_a_glb_without_requesting_a_step_upload` | covered | golden scripts recorded from this test (1) |
| `pipe_passes_on_what_the_kernel_refuses` | covered | golden scripts recorded from this test (7) |
| `pipe_open_imported_surface_points_to_solidify` | covered | Blood test: lang/state:state: a loaded open sheet points to solidify, not to a cutter |
| `pipe_radial_rejects_an_axis_that_is_not_a_letter` | covered | golden scripts recorded from this test (10) |
| `pipe_deform_rejects_an_axis_that_is_not_a_letter` | covered | golden scripts recorded from this test (12) |
| `pipe_deform_rejects_an_unknown_axis_letter` | covered | golden scripts recorded from this test (5) |
| `valid_radial_and_deform_axes_still_orient_the_part` | covered | golden scripts recorded from this test (10) |
| `compact_reports_stray_tokens_and_unknown_names` | ported | tests/golden/scripts/port_compact_refusals_* |
| `pipe_rejects_an_axis_other_than_x_y_z` | covered | golden scripts recorded from this test (16) |
| `compact_rejects_an_axis_other_than_x_y_z` | ported | tests/golden/scripts/port_compact_refusals_* |
| `valid_primitive_axes_orient_the_part` | covered | golden scripts recorded from this test (8) |
| `pipe_clamps_zero_loft_segments_without_enabling_exact_mode` | ported | tests/golden/scripts/port_loft_zero_segs |
| `pipe_rejects_duplicate_loft_elevations` | covered | golden scripts recorded from this test (1) |
| `pipe_counts_must_be_whole_and_not_negative` | covered | golden scripts recorded from this test (9) |
| `pipe_spec_kwargs_extrude2d_z0_and_readable_syntax_errors` | covered | golden scripts recorded from this test (3) |
| `pipe_nesting_limit_names_the_depth_a_script_can_write` | covered | golden scripts recorded from this test (1) |
| `pipe_rejects_non_finite_numbers_where_they_are_written` | covered | golden scripts recorded from this test (3) |
| `compact_rejects_non_finite_numbers_and_shorthand_operands` | ported | tests/golden/scripts/port_compact_refusals_* |
| `finite_numbers_still_parse_in_every_notation` | covered | golden scripts recorded from this test (1) |
| `pipe_vcolor_and_bake_color_export_glb_color0` | covered | golden scripts recorded from this test (3) |
| `pipe_warns_when_mat_with_only_a_name_does_not_reuse_the_material` | covered | golden scripts recorded from this test (17) |
| `one_leading_byte_order_mark_is_ignored` | covered | golden scripts recorded from this test (1) |
| `too_small_boxes_are_told_the_limit_everywhere` | covered | golden scripts recorded from this test (1) |
| `pipe_line_continuations_accept_lf_and_crlf_and_track_lines` | covered | golden scripts recorded from this test (4) |
| `issue_819_bend_multi_shell_arrays_stay_outward_under_strict` | covered | golden scripts recorded from this test (1) |
| `issue_805_remesh_box_slab_cut_passes_strict_without_nudge` | covered | core/remesh, core/boolean/nudge |
| `issue_802_equal_radius_sphere_cut_on_cylinder_axis_passes_strict` | covered | golden scripts recorded from this test (4) |
| `issue_830_similarity_transforms_carry_cached_checks_and_guard_huge_moves` | covered | golden scripts recorded from this test (3) |
| `issue_764_subsurf_boolean_seam_creases_and_wrinkle_hint` | covered | golden scripts recorded from this test (2) |
| `issue_838_839_pipe_bevel_all_and_top_rim_hole_warning` | covered | golden scripts recorded from this test (2) |
| `issue_850_851_852_pipe_facets_multi_section_and_grid_on` | covered | golden scripts recorded from this test (3) |

### sculta-lang/tests/visual_and_agent_loop.rs

| Test | Status | Where or why |
|---|---|---|
| `test_diagnostic_render_modes_section_wire_scale` | covered | golden scripts recorded from this test (1) |
| `test_actionable_boolean_failure_diagnostics` | covered | golden scripts recorded from this test (2) |
| `test_stdlib_topic_all_macros_parse_and_build_strict_watertight` | covered | golden scripts recorded from this test (1) |

### sculta-mcp/src/main.rs

| Test | Status | Where or why |
|---|---|---|
| `prompts_are_listed_and_filled_in` | covered | Blood test: mcp/mcp:prompts are listed and filled in |
| `resources_are_listed_and_readable` | covered | Blood test: mcp/mcp:resources are listed and readable |
| `shifted_booleans_are_refused_or_reported` | covered | golden scripts recorded from this test (3) |
| `root_confinement_refuses_outside_paths` | covered | core/fs_roots, mcp/mcp_e2e: roots |
| `base64_matches_rfc4648_vectors` | covered | core/codecs: base64 |
| `normals_topic_is_advertised_and_served` | covered | mcp: the normals topic is served |
| `jpeg_previews_validate_before_eval_and_preserve_batch_order` | covered | golden scripts recorded from this test (1) |
| `schema_and_tool_parity` | covered | golden scripts recorded from this test (4) |
| `preview_preflight_and_partial_export_receipts` | covered | golden scripts recorded from this test (1) |
| `unknown_tool_arguments_are_refused_with_the_valid_names` | covered | golden scripts recorded from this test (2) |
| `batch_export_view_inspect_part_and_staleness_lifecycle` | covered | golden scripts recorded from this test (5) |
| `delta_first_eval_and_fused_eval_out_one_turn_workflow` | covered | golden scripts recorded from this test (6) |
| `fuzz_250_mcp_session_state_machine_invariants` | covered | golden scripts recorded from this test (1) |
| `inspect_lint_on_an_empty_scene_is_not_a_pass` | covered | golden scripts recorded from this test (1) |
| `inspect_lint_reports_contacts_and_defects` | covered | golden scripts recorded from this test (2) |
| `mcp_ax_auto_lint_nested_dirs_partial_out_and_multipart_note` | covered | golden scripts recorded from this test (1) |
| `conflicting_export_targets_do_not_change_the_scene` | covered | mcp/mcp_more: conflicting export targets |
| `wrong_typed_arguments_are_refused_not_defaulted` | covered | golden scripts recorded from this test (2) |
| `issue_144_tx_rollback_without_tag_restores_latest_checkpoint` | covered | golden scripts recorded from this test (1) |
| `issue_171_preview_success_text_reports_clamped_png_dimensions` | covered | golden scripts recorded from this test (1) |
| `frames_within_limit_and_eof` | covered | mcp/mcp_more: frames split, oversized and unterminated |
| `frame_limit_includes_the_newline` | covered | mcp/mcp_more: frames split, oversized and unterminated |
| `oversized_frame_is_drained_and_the_session_recovers` | covered | mcp/mcp_more: frames split, oversized and unterminated |
| `unterminated_final_frame_behaves_like_read_line` | covered | mcp/mcp_more: frames split, oversized and unterminated |
| `issue_809_inspect_and_export_address_lint_instance_names` | covered | golden scripts recorded from this test (2) |
| `issue_808_single_export_note_lists_omitted_parts_and_instances` | covered | golden scripts recorded from this test (1) |

### sculta-mcp/tests/root_args.rs

| Test | Status | Where or why |
|---|---|---|
| `bad_roots_exit_2` | covered | the Rust test itself, run against the Blood program |
| `relative_paths_land_in_the_root_when_started_outside_it` | covered | the Rust test itself, run against the Blood program |

### sculta-print/src/bvh.rs

| Test | Status | Where or why |
|---|---|---|
| `test_bvh_raycast_axes_and_skip_face` | covered | print/bvh |
| `test_bvh_concave_ngon_and_closest_point` | covered | print/bvh |
| `test_bvh_query_aabb_negative_eps_and_deep_overflow` | gap | box query with a negative margin and a deep tree: no Blood test |

### sculta-print/src/dfm.rs

| Test | Status | Where or why |
|---|---|---|
| `test_clean_box_passes_all_checks` | covered | print/dfm, print/walls and cad/server tests |
| `test_open_non_watertight_mesh_fails_only_boundary_faces` | covered | print/dfm, print/walls and cad/server tests |
| `test_build_volume_and_exclusion_zones` | covered | Blood test: print/dfm:dfm: build volume and exclusion zones |
| `test_overhangs_sine_convention_and_sls_skip` | covered | print/dfm, print/walls and cad/server tests |
| `test_floating_islands_and_nested_hole_detection` | covered | print/dfm, print/walls and cad/server tests |
| `test_bridge_vs_unsupported_ceiling_and_cantilever` | covered | print/dfm, print/walls and cad/server tests |
| `test_wall_thickness_and_90_deg_corner_guard` | covered | print/dfm, print/walls and cad/server tests |
| `test_bed_adhesion_slender_tower_and_tipping_com` | covered | print/dfm, print/walls and cad/server tests |
| `test_audit_scene_multi_part_clearance` | covered | print/dfm, print/walls and cad/server tests |
| `test_ams_swaps_and_purge_mass_comparison` | covered | Blood test: print/dfm:dfm: colour swaps, purge and a material the printer cannot use |
| `test_collinear_bed_hull_safety` | covered | print/dfm, print/walls and cad/server tests |
| `test_closed_hollow_box_ceiling_bridge` | covered | print/dfm, print/walls and cad/server tests |
| `test_intersecting_parts_clearance_fail` | covered | print/dfm, print/walls and cad/server tests |
| `test_sculta_lang_meters_to_mm_audit_and_json_roundtrip` | covered | print/dfm, print/walls and cad/server tests |
| `test_annular_flange_and_hollow_pipe_flange_dfm` | covered | print/dfm, print/walls and cad/server tests |
| `test_l_corner_cantilever_fails_while_u_alcove_bridges` | covered | print/dfm, print/walls and cad/server tests |
| `test_extruded_2d_e_arch_and_multi_pillar_bridges` | covered | print/dfm, print/walls and cad/server tests |
| `test_concave_l_shape_clears_p1s_cutter_zone` | covered | print/dfm, print/walls and cad/server tests |
| `test_audit_scene_per_part_tipping_not_masked` | covered | print/dfm, print/walls and cad/server tests |
| `test_audit_scene_plate_center_false_h2d_dual` | covered | print/dfm, print/walls and cad/server tests |
| `test_sls_exempt_from_bed_adhesion_tipping` | covered | print/dfm, print/walls and cad/server tests |
| `test_tall_thin_angled_wall_no_false_island` | covered | print/dfm, print/walls and cad/server tests |
| `test_oob_vertex_index_returns_fail_without_panic` | covered | print/dfm, print/walls and cad/server tests |
| `test_razor_thin_wall_and_off_centroid_thin_region` | covered | print/dfm, print/walls and cad/server tests |
| `test_stl_reimported_cones_chamfers_and_slivers_wall_thickness` | covered | print/walls and print/orient |
| `test_blunt_razor_wedges_pointed_cones_pyramids_and_small_chamfers` | covered | print/dfm, print/walls and cad/server tests |
| `test_wide_planform_spearheads_fail_while_broad_pyramid_passes` | covered | print/dfm, print/walls and cad/server tests |
| `test_wide_planform_chisel_and_rounded_spearheads_fail` | covered | print/dfm, print/walls and cad/server tests |
| `test_audit_scene_oob_nan_and_empty_part_safety` | covered | print/dfm, print/walls and cad/server tests |
| `test_two_pillar_plus_cantilever_fails_bridges` | covered | print/dfm, print/walls and cad/server tests |
| `test_three_sided_sharp_needle_fails_while_broad_pyramid_passes` | covered | print/dfm, print/walls and cad/server tests |

### sculta-print/src/export_3mf.rs

| Test | Status | Where or why |
|---|---|---|
| `test_deflate_roundtrip_and_compression_ratio` | n/a | DEFLATE is std.compress in Blood |
| `test_zip_headers_crc_and_method8` | covered | print/export 3MF tests |
| `test_3mf_unit_scaling_and_namespaces` | covered | print/export 3MF tests |
| `test_3mf_multi_material_submeshes_and_slicer_metadata` | covered | Blood test: print/export:3mf: colours, escaped names and the slicer files |
| `test_3mf_scene_and_256px_thumbnail` | covered | Blood test: print/export:3mf: a scene with a modifier part and a picture |
| `scene_3mf_build_items_reference_both_placed_pins` | covered | print/export 3MF tests |
| `test_step_mm_export_and_guards` | covered | Blood test: print/export:step: millimetres, cylinders and refused meshes |
| `test_3mf_no_thumbnail_and_step_zero_length_edge` | covered | Blood test: print/export:3mf: without a picture; step: an edge of no length |
| `test_3mf_rejects_huge_nonfinite_area_and_collinear_degenerate_meshes` | covered | Blood test: print/export:3mf: endless and flat meshes are refused, an empty part is left out |

### sculta-print/src/heatmap.rs

| Test | Status | Where or why |
|---|---|---|
| `test_heatmap_mesh_5_slot_palette` | covered | print/export heatmap tests |
| `test_render_heatmap_png_valid_and_color_check` | covered | print/export heatmap tests |
| `test_render_heatmap_error_guards` | covered | print/export heatmap tests |
| `test_render_scene_heatmap_png` | covered | Blood test: print/export:heatmap: a scene, parts in the order of the report |

### sculta-print/src/lib.rs

| Test | Status | Where or why |
|---|---|---|
| `test_glb_overflow_prevalidator_rejects_crafted_offsets_and_counts` | covered | print/input tests and golden port_glb_offset_overflow |
| `test_glb_prevalidator_accepts_quantized_positions` | covered | print/input |
| `test_stdin_sniffing_uppercase_solid_and_obj_inline_comments` | covered | Blood test: print/input:input: STL and OBJ are told from scripts |
| `test_obj_isize_min_negative_index_rejected_without_panic` | covered | print/input |
| `test_try_scaled_to_mm_rejects_overflow` | covered | print/units |

### sculta-print/src/orient.rs

| Test | Status | Where or why |
|---|---|---|
| `test_rotation_matrix_matches_euler_xyz` | n/a | internal rotation matrix; print/orient tests check the turned parts |
| `test_orient_upside_down_l_bracket` | covered | print/orient tests |
| `test_orient_tall_tower_lies_flat` | covered | print/orient tests |
| `test_orient_horizontal_bridge_preserved` | covered | print/orient tests |
| `test_orient_multicolor_ams_swap_minimization` | covered | print/orient tests |
| `test_orient_rectangular_bed_z_yaw_fit` | covered | print/orient tests |
| `test_orient_tetrahedron_or_tripod_convex_hull` | covered | print/orient tests |
| `test_orient_final_audit_runs_wall_thickness` | covered | print/orient tests |
| `test_orient_empty_and_corrupt_mesh_no_panic` | covered | Blood test: print/orient:orient: empty and broken meshes are refused |
| `test_orient_high_poly_cone_tip_down_flips_onto_base` | covered | print/orient tests |
| `test_orient_twisted_wide_plate_mbr_xy_fit` | covered | print/orient tests |
| `test_orient_plate_center_false_no_negative_spill` | covered | print/orient tests |
| `test_mbr_xy_yaw_large_hull_rotating_calipers` | covered | print/orient tests |

### sculta-print/src/profiles.rs

| Test | Status | Where or why |
|---|---|---|
| `test_profile_counts_and_unique_ids` | covered | print/profiles |
| `test_aliases_and_normalization` | covered | Blood test: print/profiles:profiles: other names of printers, materials and inserts |
| `test_exclusion_zones_and_defaults` | covered | Blood test: print/profiles:profiles: zones, beds and default materials |
| `test_voron_underscore_aliases` | covered | Blood test: print/profiles:profiles: other names of printers, materials and inserts |

### sculta-print/src/units.rs

| Test | Status | Where or why |
|---|---|---|
| `test_unit_mode_parse_and_display` | covered | Blood test: print/units:units: names |
| `test_resolve_unit_scale_rules` | covered | Blood test: print/units:units: guesses and given scales |
| `test_scale_scene_preserves_last_part_and_non_manifold` | covered | print/units |
| `test_nan_and_corrupted_inf_aabb_rejected` | covered | print/units |

### sculta-print/tests/cli_and_mcp.rs

| Test | Status | Where or why |
|---|---|---|
| `test_cli_help_version_and_usage_errors` | covered | the Rust test itself, run against the Blood program |
| `test_cli_profiles_subcommand` | covered | the Rust test itself, run against the Blood program |
| `test_cli_check_formats_units_heatmap_and_exit_codes` | covered | the Rust test itself, run against the Blood program |
| `test_cli_orient_and_export_all_formats` | covered | the Rust test itself, run against the Blood program |
| `test_mcp_stdio_all_4_tools_and_protocol_boundaries` | covered | the Rust test itself, run against the Blood program |
| `test_cli_stdin_sniffing_and_bounds_regressions` | covered | the Rust test itself, run against the Blood program |
| `test_cli_bounds_endpoints_and_stdin_comment_name_sniffing` | covered | the Rust test itself, run against the Blood program |
| `test_cli_orient_overhang_cone_stl_recheck_passes` | covered | the Rust test itself, run against the Blood program |
| `test_tier5_adversarial_remediation_regressions` | covered | the Rust test itself, run against the Blood program |
| `print_instances_survive_check_orientation_and_export` | covered | the Rust test itself, run against the Blood program |
| `print_auto_units_follow_the_script_and_glb_format` | covered | the Rust test itself, run against the Blood program |
| `print_glb_uses_metres_for_vertices_and_placements` | covered | the Rust test itself, run against the Blood program |
| `print_step_keeps_cavities_and_disjoint_solids` | covered | the Rust test itself, run against the Blood program |
| `test_compact_json_detail_modes_and_output_unit` | covered | the Rust test itself, run against the Blood program |
| `test_mcp_root_limits_reads_writes_and_load` | covered | the Rust test itself, run against the Blood program |

### sculta-print/tests/library_pipeline.rs

| Test | Status | Where or why |
|---|---|---|
| `test_all_20_printers_and_9_materials_matrix` | covered | print/cli tests |
| `test_cnc_kitchen_m2_to_m5_heat_insert_bosses` | covered | print/cli tests |
| `test_unit_bridge_and_input_formats_stl_obj_glb_sculta` | covered | print/cli tests |
| `test_all_9_dfm_checks_pass_and_fail_e2e` | covered | print/cli tests |
| `test_heatmap_orient_3mf_deflate_and_step_e2e` | covered | print/cli tests |

### sculta-print/tests/placement_spec_calibration.rs

| Test | Status | Where or why |
|---|---|---|
| `issue_876_fixed_placement_nozzle_reach_and_3mf_pose` | covered | the Rust test itself, run against the Blood program |
| `issue_881_bore_spec_position_diameter_through_blind_and_1to1_matching` | covered | the Rust test itself, run against the Blood program |
| `issue_882_measured_fit_allowances_and_orientation_isolation` | covered | the Rust test itself, run against the Blood program |
| `cli_and_mcp_parity_for_placement_spec_and_calibration` | covered | the Rust test itself, run against the Blood program |

### sculta-print/tests/repeatable_results.rs

| Test | Status | Where or why |
|---|---|---|
| `first_floating_island_is_always_the_same` | covered | print/dfm: the same report every time |

### sculta-server/src/main.rs

| Test | Status | Where or why |
|---|---|---|
| `shifted_booleans_are_never_exported` | covered | mcp/mcp_e2e and server: shifted booleans |
| `exact_booleans_are_not_marked` | covered | Blood test: mcp/mcp_e2e:exact booleans are not marked |
| `unit_field_sets_the_scene_unit_and_bad_names_are_client_errors` | covered | Blood test: server/server:the unit field sets the scene unit and bad names are client errors |
| `read_line_limited_handles_multibyte_utf8_across_buffer_chunks` | n/a | line reader of the Rust server; the Blood server reads through std |
| `read_line_limited_distinguishes_too_long_and_invalid_utf8` | n/a | line reader of the Rust server; the Blood server reads through std |
| `parse_worker_count_clamps_zero_and_huge_values` | covered | Blood test: server/server:the worker count is clamped |
| `process_converts_glb_metres_to_the_requested_unit` | covered | Blood test: server/server:process converts GLB metres to the requested unit |
| `handle_connection_supports_expect_100_continue_and_rejects_bad_content_length` | covered | server: Expect 100-continue and bad Content-Length |

### sculta-sheet/tests/sheet_tests.rs

| Test | Status | Where or why |
|---|---|---|
| `bend_math_matches_standard_formulas` | covered | Blood test: sheet/sheet:bend math matches the standard formulas |
| `unfold_emits_layered_r12_dxf_and_fold_builds_analytic_watertight_step` | covered | sheet tests |

### sculta-wasm/src/lib.rs

| Test | Status | Where or why |
|---|---|---|
| `read_utf8_rejects_null_pointer_with_nonzero_len` | n/a | pointer arguments of the Rust WASM exports; the Blood module has another ABI, checked by tests/npm_smoke.mjs |
| `read_utf8_and_bytes_accept_zero_len` | n/a | pointer arguments of the Rust WASM exports; the Blood module has another ABI, checked by tests/npm_smoke.mjs |
