# Potsdam propeller (PPTC VP1304) with Tessera: CFD validation

Open-water thrust and torque of the Potsdam Propeller Test Case, meshed with [Tessera](https://github.com/Ultravis66/tessera) and solved with OpenFOAM 14, compared with the towing-tank measurements of SVA Potsdam. The same flow setup is run on three kinds of mesh, to see how much the meshing method changes the answer.

**Status, 26 December 2026: in progress. There are no results yet.** Run 1 is running, run 2 is set up, and the mesh of run 3 is not built.

## Test matrix

All runs: J = 1.2 (4.5 m/s, 900 rpm), the same solver settings.

| Run | Mesh | Cells | Mesh check | Flow run |
| --- | --- | ---: | --- | --- |
| [1](cases/1_cut_offset) | Cut cells, offset layers | 14,096,941 | OK, skewness 3.50, non-orthogonality 80.1° | running |
| [2](cases/2_snapped_planner) | Snapped cells, constraint planner layers | 13,457,102 | OK, skewness 3.50, non-orthogonality 83.9° | waiting |
| [3](cases/3_cut_planner) | Cut cells, constraint planner layers | not built | | |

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

## Flow setup

| | |
| --- | --- |
| Propeller | VP1304: diameter 0.250 m, 5 blades, pitch ratio 1.635 at 0.7 R, right-handed |
| Water | density 998.67 kg/m³, kinematic viscosity 1.070e-6 m²/s |
| Inflow and speed | 4.5 m/s along −x, 900 rpm about +x |
| Rotation | steady, rotating frame over the whole domain (MRF); blades, hub and shaft turn with it |
| Turbulence | k-omega SST, blended wall treatment; inlet intensity 1 %, viscosity ratio 10 |
| Boundaries | velocity inlet, pressure outlet, symmetry on the outer cylinder |
| Relaxation | pressure 0.2, velocity 0.7, k and omega 0.5, held for the whole run |
| Pressure equation | solved to 10 % per pass, one non-orthogonal correction |
| Schemes | first-order upwind at the start, then second order; the switch comes at the same iteration on every mesh |
| Length | at least 1,500 iterations |

A run counts as converged when the residuals have dropped by three orders of magnitude or, where they cannot, when thrust and torque have stopped moving ([ITTC 7.5-03-02-03](https://www.ittc.info/media/8165/75-03-02-03.pdf), section 3.8).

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
| Layers on the hub | none | 14 between the blades, thin single layer on nose, shaft and base |
| Blade feet | gap between blade and hub closed | corner between blade fronts and hub filled up to 1.5 mm |

Both use the same refinement zones: 1 mm round the blade tips, 2 mm round the propeller, 4 mm in the wake, then 8 and 16 mm. Run 3 takes the settings of run 2 with cut cells switched on. It also has the automatic change to another layer method switched off, so that the mesh keeps the planner's layers.

## What is here

| Folder | Content |
| --- | --- |
| `cases/` | mesh settings (`system/meshDict`), boundary conditions (`0/`), solver files and the GUI setup of each run |
| `reference/` | the measured values |
| `tools/propeller_forces.py` | KT, 10KQ and their differences from the measurements, out of a run's force file |
| `results/` | one record per finished run |

The meshes and flow fields are too large to keep here. The propeller geometry is not included either: it is free to download from [SVA Potsdam](https://www.sva-potsdam.de/en/pptc-smp11-workshop/). The surfaces used here were prepared from it in the Tessera pre-processor.

## Credit

Geometry and measurements: SVA Potsdam GmbH, Potsdam Propeller Test Case.
