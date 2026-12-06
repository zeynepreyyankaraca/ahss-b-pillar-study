# AHSS Material Selection: DP600 vs. DP980 for B-Pillar Lightweighting

**Can a stronger steel make the B-pillar lighter without making the car less safe?**

An analytical engineering study comparing two dual-phase advanced high-strength steels for an automotive B-pillar, with an interactive website that lets you change the steel data, the sheet thickness and the selection weights.

**[View the interactive site](https://zeynepreyyankaraca.github.io/ahss-b-pillar-study/)** · [Report (PDF)](docs/AHSS_B-Pillar_Report.pdf) · [Report (Word)](docs/AHSS_B-Pillar_Report.docx) · [Workbook (Excel)](docs/AHSS_Material_Selection_Analysis.xlsx)

![From pencil drawing to car](assets/screens/01-drawing.jpg)

## Key results

| Finding | Value |
|---|---|
| Tensile strength, specification midpoint (DP980 vs. DP600) | **+63.6%** |
| Minimum A80 elongation | **20% → 10%** |
| Mass saving, 1.5 mm → 1.2 mm | **−20.0%** (0.589 kg per modeled sheet) |
| Bending stiffness at 1.2 mm (∝ t³) | **−48.8%** |
| Plastic bending capacity at 1.2 mm (∝ σy·t²) | **+14.4%** |
| Strength-equivalent mass saving | **≈25–27%** where strength or crush force governs, **0%** where stiffness governs |
| Indicative weighted score | DP980 **3.35** vs. DP600 **3.05**; ranking reverses if formability is weighted above ≈35% |

**Recommendation:** keep DP600 as the reference material and treat DP980 as a candidate for strength-limited regions of the B-pillar, not as a uniform replacement. Formability evidence (hole expansion, forming limits, springback) is the decisive gap, followed by cost data. A full industrial assessment should also benchmark against press-hardened 22MnB5 and tailored solutions.

## Method

1. **Data:** ArcelorMittal specification limits for CR330Y590T-DP (DP600) and CR590Y980T-DP-LCE (DP980).
2. **Analytical models:** flat-plate mass and flexural rigidity, plastic bending moment, and mean crushing force of thin-walled sections, used to find the strength-equivalent DP980 thickness for three design-limiting requirements.
3. **Weighted selection:** crashworthiness 40%, formability 25%, lightweighting 20%, cost 15%, with a weight sensitivity analysis that locates the break-even points.

All models are idealized; results are preliminary engineering estimates, not validated component performance.

## Interactive site

| | |
|---|---|
| ![Transition](assets/screens/02-transition.jpg) | ![Car](assets/screens/03-car.jpg) |
| ![Question](assets/screens/04-question.jpg) | ![Thickness explorer](assets/screens/05-thickness.jpg) |
| ![Property profile](assets/screens/06-profile.jpg) | ![Decision matrix](assets/screens/07-decision.jpg) |

- **Hero:** a procedurally modeled, unbranded GT coupé, drawn in pencil on grid paper, then rendered in a studio as you scroll (Three.js, custom hatching and outline shaders).
- **Thickness explorer:** edit yield strength, tensile strength, elongation and sheet area; mass, stiffness, plastic bending and crush force update live.
- **Property profile:** radar chart of DP980 against the 1.5 mm DP600 reference.
- **Decision matrix:** change weights and scores and see where the ranking flips.

## Reproduce the numbers

```bash
python analysis/analysis.py
```

Standard library only; prints every value used in the report.

## Repository

```
index.html                 interactive site (GitHub Pages)
docs/                      report (PDF, Word) and Excel workbook
analysis/analysis.py       calculations behind the report
assets/                    screenshots and preview image
```

## Author

**Zeynep Reyyan Karaca**, Department of Materials Science and Technology, Turkish-German University, Istanbul
[LinkedIn](https://www.linkedin.com/in/zeynep-reyyan-karaca-a0b243285)

## References

1. ArcelorMittal Automotive, *Dual Phase steels*, product specifications.
2. WorldAutoSteel, *AHSS Application Guidelines* (press hardening steels, tailored products, cold stamping).
3. Ashby, M. F., *Materials Selection in Mechanical Design*, 4th ed., 2011.
4. Wierzbicki, T., Abramowicz, W., On the crushing mechanics of thin-walled structures, *J. Appl. Mech.* 50 (1983) 727–734.
5. Timoshenko, S., Woinowsky-Krieger, S., *Theory of Plates and Shells*, 2nd ed., 1959.

The full reference list is in the report.
