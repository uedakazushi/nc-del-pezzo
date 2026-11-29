.PHONY: pdf verify clean
pdf:
	latexmk

verify:
	python3 computations/verify_rotation_deformations.py
	python3 computations/verify_surface_kuznetsov.py
	python3 computations/verify_kuznetsov_quadratic_symmetry.py
	python3 computations/verify_kuznetsov_multicyclic.py
	python3 computations/verify_kuznetsov_fermat_plucker.py
	python3 computations/verify_kuznetsov_null_obstruction.py
	python3 computations/verify_degree_one_period_quadratic.py
	python3 computations/verify_degree_one_period_fibres.py
	python3 computations/verify_degree_two_period.py
	python3 computations/verify_degree_two_hessian_rigidity.py
	python3 computations/verify_degree_one_hessian_counterexample.py
	python3 computations/verify_degree_two_nodal_extension.py
	python3 computations/verify_degree_one_nodal_extension.py
	python3 computations/verify_degree_one_candidate_geometry.py
	python3 computations/verify_degree_one_exceptional_null.py
	python3 computations/verify_kuznetsov_gluing_normal_form.py
	python3 computations/verify_kuznetsov_gluing_poisson_scale.py
	python3 computations/verify_kuznetsov_orbit_compute.py --full
	python3 computations/extract_shadow_jet.py --self-check
	python3 computations/verify_kuznetsov_shadow_certificate.py
	python3 computations/verify_formal_geometry.py
	python3 computations/verify_finite_families.py
	python3 computations/verify_cubic_top.py
	python3 computations/verify_elliptic_curve.py
	python3 computations/verify_degree_one_top.py
	python3 computations/verify_degree_one_curve.py
	python3 computations/verify_degree_one_center_jet.py
	python3 computations/verify_degree_two_gorenstein_curve.py
	python3 computations/verify_degree_one_integral_curve.py
	python3 computations/verify_poisson_shadow.py
	python3 computations/verify_degree_one_shadow_top.py
	python3 computations/verify_degree_two_shadow_top.py

clean:
	latexmk -C
