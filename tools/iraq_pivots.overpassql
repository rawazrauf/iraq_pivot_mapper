[out:json][timeout:900][maxsize:2000000000];
area["ISO3166-1"="IQ"][admin_level=2]->.iq;
area["ISO3166-2"~"^IQ-"][admin_level=4]->.govs;
foreach.govs->.g(
  .g out tags;
  way["irrigation"="pivot"](area.g);
  out ids;
);
way["irrigation"="pivot"](area.iq);
out meta geom;
