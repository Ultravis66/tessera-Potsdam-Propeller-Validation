# Potsdam propeller (PPTC VP1304) with Tessera: CFD validation

Open-water thrust and torque of the Potsdam Propeller Test Case, meshed with [Tessera](https://github.com/Ultravis66/tessera) and solved with OpenFOAM 14, compared with the towing-tank measurements of SVA Potsdam. The same flow setup is run on three kinds of mesh, to see how much the meshing method changes the answer.

![Tip and hub vortices behind the propeller, run 1 with k-kL-omega](pictures/flow_vortices_q.png)

## Results

Run 1 (cut cells, offset layers, 14.1 million cells) at J = 1.2, with three turbulence models on the same mesh. Blades only, as measured. Means over the last 200 iterations.

| Turbulence model | Thrust | Difference | Torque | Difference | Efficiency | Swing of thrust, torque | Iteration |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| **Measured** | **258.8 N** | | **17.03 N m** | | **0.726** | | |
| [k-omega SST](cases/1_cut_offset), fully turbulent | 224.7 N | −13.2 % | 16.09 N m | −5.5 % | 0.667 | 0.1 %, 0.1 % | 682 |
| [k-omega SST with transition](cases/1_cut_offset_sst_transition) (γ-Reθ) | 240.7 N | −7.0 % | 16.27 N m | −4.4 % | 0.706 | 0.2 %, 0.3 % | 1,403 |
| [**k-kL-omega**](cases/1_cut_offset_kkl_omega) (transition) | **244.7 N** | **−5.5 %** | **16.75 N m** | **−1.6 %** | **0.697** | 0.2 %, 0.5 % | 1,557 |

Letting the boundary layer be laminar where it is laminar brings back 6 to 8 of the 13 points missing in thrust. k-kL-omega is the closest on both thrust and torque. The records are in [`results/`](results).

### Why the models differ

Friction on the suction side, the same scale in all three (0 to 600 Pa). Plain SST has turbulent friction over most of the blade. With the transition models most of it stays laminar (blue). k-kL-omega also shows a wedge of turbulent flow near the tip.

| k-omega SST | SST with transition | k-kL-omega |
| --- | --- | --- |
| ![k-omega SST](pictures/flow_friction_sst.png) | ![SST with transition](pictures/flow_friction_sst_transition.png) | ![k-kL-omega](pictures/flow_friction_kkl_omega.png) |

### What is still low

* All three runs are below published results made with the same kind of model (see [How a mesh is judged](#how-a-mesh-is-judged)): plain SST by 2.4 points in thrust, SST with transition by about 5. Part of the difference is therefore not the turbulence model.
* What it is has not been separated. Candidates in this mesh and setup: the nose of the leading edge has only two or three cells across it at 0.7 R, the boundary layers get thin where the cell size changes near the edges, the average y+ on the blades is about 3 where the published transition runs have 0.4, and the correction for non-orthogonal cells is limited.
* The turbulence intensity (1 %) was set beforehand, as in the published runs. It was not adjusted to match the measurement.

## The flow

Run 1 with k-kL-omega, iteration 1,557. All pictures on this page are made in the Tessera GUI.

| | |
| --- | --- |
| ![Speed in a lengthwise cut](pictures/flow_wake_speed.png) Speed in a lengthwise cut. The jet behind the blades, the tip vortices along its edge and the slow water behind the end of the shaft. | ![Speed round the blade section](pictures/flow_section_speed.png) Speed round the blade in the plane z = 87.5 mm (0.7 R at the blade's axis). |
| ![Pressure, suction side](pictures/flow_pressure_front.png) Pressure on the suction side, seen from the front. | ![Pressure, pressure side](pictures/flow_pressure_back.png) Pressure on the pressure side, seen from behind, hub and shaft hidden. |

![The boundary layer on the blade](pictures/flow_boundary_layer.png)

The boundary layer on the suction side at mid-chord, 3 mm wide. The speed is the one seen from the tank: the water at the wall moves with the blade at about 8 m/s (red), and half a millimetre further out it has the speed of the flow round the blade.

The vortices in the picture at the top are the surface where the Q criterion is 5,000 1/s², coloured by speed, with the cells closer than 3.5 mm to a wall left out.

## The mesh of run 1

![Surface mesh of the propeller](pictures/mesh_propeller.png)

| | |
| --- | --- |
| ![Refinement round the propeller](pictures/mesh_refinement.png) Refinement round the propeller and in the wake. | ![Blade section](pictures/mesh_section.png) The blade in the plane z = 87.5 mm. |
| ![Layers at the leading edge](pictures/mesh_layers_leading_edge.png) Boundary layers at the leading edge. | ![Layers at the trailing edge](pictures/mesh_layers_trailing_edge.png) Boundary layers at the trailing edge. |

![Whole cells round the blade](pictures/mesh_cells_3d.png)

Whole cells in 3D: the stacks of boundary-layer cells on both sides of the blade and the Cartesian cells outside them.

## Test matrix

All runs: J = 1.2 (4.5 m/s, 900 rpm). Run 1 is made with three turbulence models to find the one for the other two meshes, which then get the same settings.

| Run | Mesh | Cells | Mesh check |
| --- | --- | ---: | --- |
| [1](cases/1_cut_offset) | Cut cells, offset layers | 14,096,941 | OK, skewness 3.50, non-orthogonality 80.1° |
| [2](cases/2_snapped_planner) | Snapped cells, constraint planner layers | 13,457,102 | OK, skewness 3.50, non-orthogonality 83.9° |
| [3](cases/3_cut_planner) | Cut cells, constraint planner layers | | |

## Reference

SVA Potsdam's measured values for the blades alone, at 15 revolutions per second ([table](reference/pptc_open_water.csv)). The operating point of this study is in bold.

| J | Inflow | KT | 10KQ | Thrust | Torque |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 0.6 | 2.25 m/s | 0.6288 | 1.3964 | 551.9 N | 30.64 N m |
| 0.8 | 3.00 m/s | 0.5100 | 1.1780 | 447.6 N | 25.85 N m |
| 1.0 | 3.75 m/s | 0.3994 | 0.9749 | 350.6 N | 21.39 N m |
| **1.2** | **4.50 m/s** | **0.2949** | **0.7760** | **258.8 N** | **17.03 N m** |
| 1.4 | 5.25 m/s | 0.1878 | 0.5588 | 164.8 N | 12.26 N m |

KT and 10KQ are from Barkmann, Heinke and Lübke, smp'11 workshop, [Table 4](https://www.marinepropulsors.com/proceedings/2011/II-1_Barkmann.pdf); thrust and torque follow from them with the water and speed below. The measurements are in [SVA Report 3752](https://www.sva-potsdam.de/wp-content/uploads/2016/04/SVA_report_3752.pdf). The report states no measurement uncertainty.

The computed force is taken on the blades only, without hub and shaft, as in the reference.

## How a mesh is judged

Each run is compared with two things: the measurement, and published results made with the same turbulence model.

**With k-omega SST, thrust about 10 % below the measurement is expected at J = 1.2.** SST treats the whole blade boundary layer as turbulent. On the model propeller part of it is laminar. Published SST results are low by the same amount in OpenFOAM and in STAR-CCM+, and the gap grows with J ([table](reference/published_cfd.csv)):

| J | Thrust, OpenFOAM [1] | Thrust, STAR-CCM+ [1] | Thrust, STAR-CCM+ [2] | Torque, OpenFOAM [1] | Torque, STAR-CCM+ [1] | Torque, STAR-CCM+ [2] |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0.6 | −0.6 % | −0.6 % | −1.1 % | +2.0 % | +2.0 % | +1.9 % |
| 0.8 | −2.0 % | −2.2 % | −2.7 % | +1.4 % | +1.1 % | +0.8 % |
| 1.0 | −5.2 % | −5.5 % | −6.0 % | −0.3 % | −0.8 % | −1.4 % |
| **1.2** | **−9.4 %** | **−10.1 %** | **−10.8 %** | **−2.4 %** | **−3.3 %** | **−4.4 %** |
| 1.4 | −17.4 % | −18.5 % | −19.1 % | −6.7 % | −7.9 % | −8.9 % |

So at J = 1.2:

* Thrust 9 to 11 % low and torque 2 to 4 % low is what this model gives. It is not a miss of the mesh.
* What the mesh or the setup has to answer for is the part outside that range, and the difference between the meshes.
* The difference from the measurement is still recorded for every run.

With a transition model (γ-Reθ, 1 % turbulence intensity) the same authors [1] come within 2 % on thrust at J = 1.2: −1.6 % with OpenFOAM and −0.8 % with STAR-CCM+. Their meshes have an average y+ of 0.4; the blade layers here give about 3.

### The setup against the published ones

| | Here | Published |
| --- | --- | --- |
| Rotation | steady, rotating frame | the same [1, 3, 4]; [2] describes an unsteady calculation |
| Velocity, turbulence schemes | second order, first order | the same in the OpenFOAM runs of [1] and in [4] |
| Inlet turbulence | intensity 1 %, viscosity ratio 10 | the same in the SST runs of [1] |
| Radius of the domain | 5 diameters (run 1), 12 (run 2) | 5 diameters [1, 2], 2.5 [3, 4] |
| Average y+ on the blades | about 3 (run 1) | 0.4 [1], about 1 [3], 30 to 100 [4] |
| Gap between blade and hub | closed | closed [3, 4] |
| Forces | blades only | blades only [2, 4] |
| Relaxation of p, U, turbulence | 0.2, 0.7, 0.5 (0.7 in the transition runs) | not stated; OpenFOAM 14's steady MRF examples use 0.3, 0.5 to 0.7, 0.5 to 0.7 |

One difference from OpenFOAM's MRF examples is not tested: the correction for non-orthogonal cells is limited here (0.33), and not limited there.

1. V. Gallotti, S. Gaggero, [A CFD investigation on scale effects of open and ducted propellers](https://www.tandfonline.com/doi/full/10.1080/20464177.2026.2647616), Journal of Marine Engineering & Technology, 2026.
2. J. Felicjancik, S. Kowalczyk, K. Felicjancik, K. Kawecki, [Numerical Simulations of Hydrodynamic Open-Water Characteristics of a Ship Propeller](https://www.cto.gda.pl/images/Publikacje/2016-Felicjancik-Kowalczyk-PMR.pdf), Polish Maritime Research 4/2016 (STAR-CCM+).
3. A. Sikirica, Z. Čarija, L. Kranjčević, I. Lučin, [Grid Type and Turbulence Model Influence on Propeller Characteristics Prediction](https://www.mdpi.com/2077-1312/7/10/374), Journal of Marine Science and Engineering, 2019 (Fluent and STAR-CCM+).
4. O. Klerebrant Klasson, T. Huuva, [smp'11 workshop, paper II-2.1](https://www.marinepropulsors.com/smp/files/downloads/smp11_workshop/smp11_workshop/II-2.1_Klerebrant_Klasson.pdf) (OpenFOAM).

## Flow setup

| | |
| --- | --- |
| Propeller | VP1304: diameter 0.250 m, 5 blades, pitch ratio 1.635 at 0.7 R, right-handed |
| Water | density 998.67 kg/m³, kinematic viscosity 1.070e-6 m²/s |
| Inflow and speed | 4.5 m/s along −x, 900 rpm about +x |
| Rotation | steady, rotating frame over the whole domain (MRF); blades, hub and shaft turn with it |
| Turbulence | k-omega SST, k-omega SST with transition (γ-Reθ), k-kL-omega; inlet intensity 1 %, viscosity ratio 10 |
| Walls | valid at any y+: Spalding wall function for the eddy viscosity, blended omega, zero gradient for k |
| Boundaries | velocity inlet, pressure outlet, symmetry on the outer cylinder |
| Relaxation | pressure 0.2, velocity 0.7; turbulence 0.5 with plain SST, 0.7 with the transition models |
| Pressure equation | solved to 10 % per pass, one non-orthogonal correction |
| Schemes | first-order upwind until the run has settled, then second order until it has settled again |

A run has settled when, over the last 200 iterations, thrust and torque each stay within 0.5 % with no drift left and the continuity error has stopped falling. The same rule is used on every mesh. Runs go on past that point, up to 3,000 iterations, to make sure the forces do not move again. The ITTC guideline ([7.5-03-02-03](https://www.ittc.info/media/8165/75-03-02-03.pdf), section 3.8) asks for residuals three orders of magnitude down, or steady forces where that is not reached.

### The transition runs

Both start from the plain SST result at iteration 682 and differ from each other in the turbulence model only.

* The models are OpenFOAM's `kOmegaSSTLM` and `kkLOmega` with two corrections, built by Tessera as `libtransitionModels.so`: the onset is worked out in the rotating frame, and the turbulence of the inflow is held up to the propeller. Without the second one it dies away on the way to the blades.
* The incoming turbulence is k = 0.00304 m²/s² with omega = 284 1/s for SST, and the same state for k-kL-omega, whose omega is 0.09 times that of SST (25.5 1/s).
* Every setting is in `system/solverSetup.json` of the case, as the GUI wrote it.

### Start of the run

The runs start from a potential flow at full rotation with zero pressure. This start and the first 20 iterations are made on the command line, and the run is continued from there in the Tessera GUI. Starts that did not work on the mesh of run 1:

* A far-field condition on the outer cylinder let the water out sideways behind the inlet. Only 0.7 to 1 m/s of the 4.5 m/s reached the propeller, and the speed ran away behind the blades.
* The GUI's own potential-flow start, with a loosened pressure tolerance, diverged within 6 iterations. It differs from the working start in two ways, a looser potential solution and a computed starting pressure; which one matters was not separated.

## The meshes

Each mesh was used as it was built; none was changed for these runs. They are not identical apart from the method, and that has to be kept in mind when the results are compared:

| | Run 1 | Run 2 |
| --- | --- | --- |
| Outer cylinder | radius 1.25 m, x from −2.5 to 1.25 m | radius 3 m, x from −3 to 5 m |
| Blade cells | 1 mm; 0.5 mm where the blade is thinner than 1.2 mm, 0.125 mm below 0.4 mm | 0.5 mm |
| Layers on the blades | 14, first cell 15 µm (thinner on the thin edges) | 14, first cell 15 µm |
| Average y+ by area | main blade surface 3.2, blade edges 1.6, thinnest edges 0.8, hub 113, shaft 191 | |
| Layers on the hub | none | 14 between the blades, thin single layer on nose, shaft and base |
| Blade feet | gap between blade and hub closed | corner between blade fronts and hub filled up to 1.5 mm |

Both use the same refinement zones: 1 mm round the blade tips, 2 mm round the propeller, 4 mm in the wake, then 8 and 16 mm. Run 3 takes the settings of run 2 with cut cells switched on. It also has the automatic change to another layer method switched off, so that the mesh keeps the planner's layers.

## What is here

| Folder | Content |
| --- | --- |
| `cases/` | mesh settings (`system/meshDict`), boundary conditions (`0/`), solver files and the GUI setup of each run |
| `results/` | thrust, torque and their coefficients of each run, against the measurement and the published results |
| `pictures/` | the pictures on this page, 2400 x 1500 |
| `reference/` | the measured values, and published CFD results for the same propeller |
| `tools/propeller_forces.py` | KT and 10KQ out of a run's force file, against the measurements and against the published results with the same turbulence model |

The meshes and flow fields are too large to keep here. The propeller geometry is not included either: it is free to download from [SVA Potsdam](https://www.sva-potsdam.de/en/pptc-smp11-workshop/). The surfaces used here were prepared from it in the Tessera pre-processor.

## Credit

Geometry and measurements: SVA Potsdam GmbH, Potsdam Propeller Test Case.
