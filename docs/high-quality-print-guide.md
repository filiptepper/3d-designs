Use these considerations when I ask you to "prepare the model for high quality printing". The printer is Bambu Lab A1 with PLA or PETG filament.

When done, export the model and profile to Bambu Studio and explain the decisions you have made.

1. Analyze the model and decide on the best orientation for printing.
2. Decide on the layer height.
3. Decide on the infill percentage and pattern.
4. Decide on the supports.
5. Decide on the brim/raft/skirt.
6. Decide on the print speed.
7. Decide on the cooling settings.
8. Decide on the material settings.
9. Decide on the printer settings.
10. Export the model as an STL file.

PLA checklist:
1. Print at the upper nozzle range: Run 210–225 °C for standard PLA and 215–235 °C for Silk PLA (up to 240 °C at higher speeds; print a temperature tower per brand and drop 5 °C if stringing occurs).
2. Slow and lock outer wall speed: Set Outer Wall Speed to 30–60 mm/s (start at 50 mm/s; keep inner walls and infill fast) and cap maximum volumetric flow (e.g., Bambu Studio's Silk preset uses 7.5 mm³/s; user profiles commonly run 7.5–10 mm³/s).
3. Eliminate gloss banding: Enable "Don't slow down outer walls" (plus "Consistent Surface" cooling slowdown logic in Bambu Studio/OrcaSlicer) and verify in the slicer's Speed Preview that outer walls render as one uniform speed color.
4. Use fine layers and full cooling: Set layer height to 0.12–0.16 mm on curved surfaces (avoid 0.08 mm at high speed on Silk PLA, which Bambu Lab warns can produce fish-scale artifacts) and keep part cooling at 100% after layers 1–3.

PETG checklist:
1. Print hot: Set nozzle temperature to 240–255 °C (240–260 °C for high-flow/PETG-HF; printing toward the cold end dulls the surface and weakens layer adhesion).
2. Slow outer walls and cap flow: Run outer walls at 30–60 mm/s (up to 60–90 mm/s on high-flow hotends) and cap volumetric flow at 10–15 mm³/s for standard PETG.
3. Use moderate cooling: Set part cooling fan to 20–50% (0% for layers 1–4). (Note: One experimental study achieved optimal PETG surface quality using 80% model fan with 0% side fan.)

When using a 0.4 mm hardened steel nozzle, raise nozzle temperature by +5 to +10 °C to maintain gloss.