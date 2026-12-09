# Which constellations does an orbital plane cross?

The October calculation follows the direction to the Sun over one full revolution in a fixed orbital plane. For a Keplerian ellipse this direction runs around the great circle perpendicular to the plane normal. Eccentricity changes the time spent in each direction. Once the inclination $i$ and ascending node $\Omega$ are specified, an ecliptic basis for that circle is
$$
P=(\cos\Omega,\sin\Omega,0),\qquad
Q=(-\sin\Omega\cos i,\cos\Omega\cos i,\sin i).
$$
The sky direction is $P\cos u+Q\sin u$. Rotating that basis from the J2000 mean ecliptic to the B1875 equator puts the circle in the frame of Nancy Roman’s constellation table. Each right ascension edge is a meridian plane; each declination edge fixes the third coordinate. Solving for all their intersections splits the circle into open arcs on which the constellation label is constant. Testing the midpoint of each arc counts even short crossings. An isolated boundary contact contributes no arc. [Roman’s boundary catalog](https://cdsarc.cds.unistra.fr/viz-bin/cat/VI/42)

## Recovered counts

| Planet | Count | Dwarf planet | Count |
| --- | ---: | --- | ---: |
| Mercury | 15 | Ceres | 14 |
| Venus | 14 | Pluto | 16 |
| Earth | 13 | Haumea | 17 |
| Mars | 14 | Makemake | 20 |
| Jupiter | 14 | Eris | 21 |
| Saturn | 15 | | |
| Uranus | 14 | | |
| Neptune | 15 | | |

Together the 13 sets contain 42 constellations. Their common intersection is empty. Six occur for 12 worlds (Cetus, Gemini, Libra, Ophiuchus, Sagittarius and Virgo), and 18 occur for a single world. [Lists of constellations](constellations.json)

## Inputs and reproduction

The [frozen orbital planes](orbital-planes.json) record the angles, source and epoch used for this independent reconstruction. For the eight planets the J2000 mean elements come from JPL Table 1 (Earth uses the Earth–Moon barycenter). For Pluto the primary calculation uses the heliocentric system barycenter, Horizons target 9 at JD 2451545.0. The four other dwarf planets use JPL small-body osculating elements at JD 2461200.5, with J2000 ecliptic/equinox. [JPL approximate planetary positions](https://ssd.jpl.nasa.gov/planets/approx_pos.html) · [JPL Horizons](https://ssd.jpl.nasa.gov/horizons/manual.html) · [JPL small-body data](https://ssd-api.jpl.nasa.gov/doc/sbdb_query.html)

Two entries check the sensitivity to those choices. Eris has the same 21 labels using the October angles $44.1442^\circ$ and $35.9046^\circ$. Pluto’s heliocentric body-center osculating plane (Horizons target 999) at J2000 also crosses Eridanus, giving 17. The distinction matters when reproducing a count from a rounded or undated orbit.

Run `python3 -m pip install astropy==8.0.3` and then `python3 verify.py`. The calculation uses the boundary data packaged with Astropy, ERFA’s IAU 1976 precession matrix, and J2000 mean obliquity 84381.448 arcseconds. The checker recomputes each constellation set from the local orbital elements without a network request.
