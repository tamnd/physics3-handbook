/* A1, chapter 3, fig:kep-loop-geometry. Why Mars loops, as figs/A1/a1-03-loop-geometry.py: the orbits of the Earth
   and Mars seen from above the north pole of the ecliptic, to scale, with their places every 16 days from
   10 November 2024 to 18 March 2025 (numbered 1 to 9) and the line of sight from the Earth to Mars at each date. The
   band at the top is the place of Mars on the sky at the same dates: its geocentric ecliptic longitude across, east on
   the left, and its latitude up, stretched two times. The vectors are those of the still, heliocentric, in the
   ecliptic of J2000, every 2 days from JPL Horizons (data/A1/horizons-sky, earth-mars-2024-2025.csv, the rows from
   29 October 2024 to 1 April 2025), and the drawing is turned so that the direction from the Sun to Mars on
   13 January 2025 points up the page, as the still. Between the rows the vectors are interpolated with a cubic
   through four rows, which is good to 1e-7 au. The reader sets the date, at 0 h, from 10 November 2024 to
   18 March 2025. The accent line of sight, the rings on the two orbits and the ring on the band follow that date.
   The model gives the geocentric ecliptic longitude lambda of Mars, its daily motion d lambda/dt (east positive),
   the distance from the Earth to Mars, the right ascension (J2000, obliquity 23.43928 degrees), the distances from
   the Sun and the speeds of the two planets. The calendar day of an event is the day in which it falls: Mars stands
   still in right ascension on 7 December 2024 and on 24 February 2025, 79 days apart, and moves 20.4 degrees west in
   right ascension and 19.2 degrees along the ecliptic in between; it is nearest the Earth, 0.642 au, on 12 January
   and at opposition (lambda of Mars minus the longitude of the Sun is 180 degrees) on 16 January
   (sec:kep-wanderers). At the start value, 13 January 2025, place 5 of the still, the picture is the still. */
phbFigure("retrograde", (function () {
  var S = 1.375;                                          // px of this drawing in a point of the still
  var W = 252.5, H = 324.6, D = Math.PI / 180;
  var JD0 = 2460612.5, JD_NOV10 = 2460624.5;              // the first row (29 October 2024, 0 h) and the date 0
  var I0 = 38, KX = 0.115, KY = 0.23, YB = 2.65, YS = 2.15; // the row of 13 January 2025; the band, as the still
  var EPS = 23.43928 * D, AU_KM = 149597870.7;
  var EN = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October",
    "November", "December"];
  var EX = [0.8065257, 0.7853931, 0.7633052, 0.7402886, 0.7163717, 0.6915849, 0.6659599, 0.6395292, 0.6123250,
    0.5843792, 0.5557224, 0.5263853, 0.4964000, 0.4658004, 0.4346222, 0.4029032, 0.3706824, 0.3380009, 0.3049007,
    0.2714253, 0.2376185, 0.2035237, 0.1691838, 0.1346399, 0.0999322, 0.0651001, 0.0301840, -0.0047748, -0.0397336,
    -0.0746486, -0.1094755, -0.1441691, -0.1786834, -0.2129728, -0.2469917, -0.2806964, -0.3140450, -0.3469979,
    -0.3795169, -0.4115650, -0.4431051, -0.4741000, -0.5045117, -0.5343024, -0.5634341, -0.5918690, -0.6195698,
    -0.6464996, -0.6726232, -0.6979081, -0.7223244, -0.7458454, -0.7684458, -0.7901018, -0.8107902, -0.8304877,
    -0.8491718, -0.8668198, -0.8834100, -0.8989213, -0.9133334, -0.9266274, -0.9387864, -0.9497968, -0.9596485,
    -0.9683340, -0.9758479, -0.9821855, -0.9873431, -0.9913171, -0.9941046, -0.9957030, -0.9961107, -0.9953268,
    -0.9933516, -0.9901867, -0.9858360, -0.9803067];
  var EY = [0.5798738, 0.6073389, 0.6340674, 0.6600236, 0.6851735, 0.7094847, 0.7329269, 0.7554723, 0.7770952,
    0.7977715, 0.8174774, 0.8361886, 0.8538800, 0.8705267, 0.8861048, 0.9005914, 0.9139653, 0.9262068, 0.9372986,
    0.9472257, 0.9559759, 0.9635400, 0.9699108, 0.9750829, 0.9790513, 0.9818110, 0.9833566, 0.9836836, 0.9827886,
    0.9806699, 0.9773275, 0.9727636, 0.9669828, 0.9599924, 0.9518029, 0.9424272, 0.9318805, 0.9201790, 0.9073389,
    0.8933767, 0.8783086, 0.8621514, 0.8449232, 0.8266435, 0.8073337, 0.7870167, 0.7657179, 0.7434650, 0.7202887,
    0.6962216, 0.6712976, 0.6455507, 0.6190144, 0.5917218, 0.5637053, 0.5349980, 0.5056334, 0.4756459, 0.4450713,
    0.4139464, 0.3823098, 0.3502019, 0.3176649, 0.2847428, 0.2514794, 0.2179174, 0.1840982, 0.1500621, 0.1158484,
    0.0814961, 0.0470444, 0.0125327, -0.0219994, -0.0565112, -0.0909616, -0.1253080, -0.1595069, -0.1935141];
  var EZ = [-0.0000377, -0.0000379, -0.0000382, -0.0000388, -0.0000398, -0.0000414, -0.0000434, -0.0000458,
    -0.0000482, -0.0000503, -0.0000519, -0.0000528, -0.0000531, -0.0000529, -0.0000524, -0.0000519, -0.0000515,
    -0.0000515, -0.0000519, -0.0000528, -0.0000541, -0.0000556, -0.0000570, -0.0000581, -0.0000584, -0.0000582,
    -0.0000573, -0.0000561, -0.0000546, -0.0000532, -0.0000521, -0.0000514, -0.0000511, -0.0000513, -0.0000518,
    -0.0000524, -0.0000527, -0.0000526, -0.0000518, -0.0000503, -0.0000484, -0.0000461, -0.0000438, -0.0000416,
    -0.0000398, -0.0000384, -0.0000376, -0.0000372, -0.0000370, -0.0000368, -0.0000362, -0.0000351, -0.0000333,
    -0.0000310, -0.0000282, -0.0000252, -0.0000223, -0.0000196, -0.0000174, -0.0000156, -0.0000145, -0.0000138,
    -0.0000132, -0.0000126, -0.0000114, -0.0000097, -0.0000073, -0.0000044, -0.0000013, 0.0000020, 0.0000051,
    0.0000078, 0.0000101, 0.0000118, 0.0000129, 0.0000136, 0.0000142, 0.0000150];
  var MX = [0.3273911, 0.3010502, 0.2746120, 0.2480856, 0.2214799, 0.1948037, 0.1680659, 0.1412750, 0.1144399,
    0.0875690, 0.0606709, 0.0337541, 0.0068269, -0.0201024, -0.0470255, -0.0739343, -0.1008208, -0.1276770,
    -0.1544949, -0.1812666, -0.2079845, -0.2346409, -0.2612282, -0.2877388, -0.3141653, -0.3405004, -0.3667368,
    -0.3928673, -0.4188848, -0.4447823, -0.4705529, -0.4961897, -0.5216859, -0.5470348, -0.5722298, -0.5972645,
    -0.6221323, -0.6468269, -0.6713420, -0.6956714, -0.7198091, -0.7437489, -0.7674849, -0.7910112, -0.8143221,
    -0.8374118, -0.8602747, -0.8829053, -0.9052980, -0.9274475, -0.9493485, -0.9709957, -0.9923839, -1.0135082,
    -1.0343634, -1.0549447, -1.0752471, -1.0952660, -1.1149966, -1.1344343, -1.1535746, -1.1724130, -1.1909450,
    -1.2091664, -1.2270729, -1.2446604, -1.2619246, -1.2788617, -1.2954677, -1.3117386, -1.3276707, -1.3432602,
    -1.3585034, -1.3733968, -1.3879369, -1.4021202, -1.4159433, -1.4294030];
  var MY = [1.5037946, 1.5118830, 1.5194830, 1.5265948, 1.5332185, 1.5393542, 1.5450025, 1.5501639, 1.5548391,
    1.5590289, 1.5627344, 1.5659566, 1.5686968, 1.5709564, 1.5727369, 1.5740398, 1.5748670, 1.5752203, 1.5751015,
    1.5745130, 1.5734567, 1.5719350, 1.5699503, 1.5675051, 1.5646020, 1.5612437, 1.5574329, 1.5531726, 1.5484657,
    1.5433153, 1.5377244, 1.5316964, 1.5252346, 1.5183422, 1.5110229, 1.5032800, 1.4951173, 1.4865384, 1.4775470,
    1.4681471, 1.4583424, 1.4481370, 1.4375348, 1.4265400, 1.4151566, 1.4033890, 1.3912413, 1.3787179, 1.3658231,
    1.3525615, 1.3389374, 1.3249554, 1.3106202, 1.2959363, 1.2809084, 1.2655414, 1.2498399, 1.2338088, 1.2174530,
    1.2007774, 1.1837871, 1.1664869, 1.1488819, 1.1309774, 1.1127783, 1.0942899, 1.0755175, 1.0564661, 1.0371413,
    1.0175482, 0.9976923, 0.9775790, 0.9572138, 0.9366021, 0.9157494, 0.8946614, 0.8733435, 0.8518015];
  var MZ = [0.0234827, 0.0242982, 0.0251059, 0.0259055, 0.0266968, 0.0274797, 0.0282538, 0.0290190, 0.0297751,
    0.0305219, 0.0312593, 0.0319869, 0.0327048, 0.0334126, 0.0341102, 0.0347974, 0.0354741, 0.0361402, 0.0367954,
    0.0374397, 0.0380728, 0.0386946, 0.0393051, 0.0399040, 0.0404913, 0.0410667, 0.0416303, 0.0421819, 0.0427213,
    0.0432485, 0.0437633, 0.0442657, 0.0447556, 0.0452328, 0.0456973, 0.0461490, 0.0465878, 0.0470136, 0.0474264,
    0.0478261, 0.0482126, 0.0485858, 0.0489457, 0.0492923, 0.0496254, 0.0499450, 0.0502511, 0.0505437, 0.0508226,
    0.0510879, 0.0513394, 0.0515773, 0.0518014, 0.0520117, 0.0522082, 0.0523909, 0.0525598, 0.0527147, 0.0528558,
    0.0529831, 0.0530964, 0.0531958, 0.0532813, 0.0533530, 0.0534107, 0.0534545, 0.0534845, 0.0535006, 0.0535029,
    0.0534913, 0.0534659, 0.0534267, 0.0533737, 0.0533070, 0.0532265, 0.0531324, 0.0530247, 0.0529033];
  var IDX = [], j;
  for (j = -4; j <= 4; j++) IDX.push(I0 + 8 * j);         // every 16 days, rows 2 days apart

  function row(A, B, C, i) { return [A[i], B[i], C[i]]; }
  // the heliocentric vector of a body at the Julian date t: a cubic through the four rows around t
  function at(A, B, C, t) {
    var x = (t - JD0) / 2, i = Math.min(Math.max(Math.floor(x) - 1, 0), A.length - 4), out = [0, 0, 0], k, m;
    for (k = 0; k < 4; k++) {
      var w = 1;
      for (m = 0; m < 4; m++) if (m !== k) w *= (x - (i + m)) / (k - m);
      out[0] += w * A[i + k]; out[1] += w * B[i + k]; out[2] += w * C[i + k];
    }
    return out;
  }
  function earth(t) { return at(EX, EY, EZ, t); }
  function mars(t) { return at(MX, MY, MZ, t); }
  function mod360(x) { return ((x % 360) + 360) % 360; }
  // the geocentric ecliptic longitude and latitude, the right ascension (degrees) and the distance (au) of Mars
  function sky(e, m) {
    var d = [m[0] - e[0], m[1] - e[1], m[2] - e[2]], r = Math.hypot(d[0], d[1], d[2]);
    var y = d[1] * Math.cos(EPS) - d[2] * Math.sin(EPS);
    return { lam: mod360(Math.atan2(d[1], d[0]) / D), bet: Math.asin(d[2] / r) / D, ra: mod360(Math.atan2(y, d[0]) / D),
      r: r, sun: mod360(Math.atan2(-e[1], -e[0]) / D) };
  }
  function skyAt(t) { return sky(earth(t), mars(t)); }
  function wrap(x) { return ((x + 540) % 360) - 180; }
  // the rates (degrees a day) of the longitude and of the right ascension at t
  function rates(t) {
    var a = skyAt(t + 0.01), b = skyAt(t - 0.01);
    return [wrap(a.lam - b.lam) / 0.02, wrap(a.ra - b.ra) / 0.02];
  }
  function speed(f, t) {
    var a = f(t + 0.01), b = f(t - 0.01);
    return Math.hypot(a[0] - b[0], a[1] - b[1], a[2] - b[2]) / 0.02 * AU_KM / 86400;
  }
  // the time in [t0, t1] where g changes sign, by bisection
  function root(g, t0, t1) {
    var g0 = g(t0);
    for (var n = 0; n < 50; n++) {
      var tm = (t0 + t1) / 2, gm = g(tm);
      if ((gm > 0) === (g0 > 0)) { t0 = tm; g0 = gm; } else t1 = tm;
    }
    return (t0 + t1) / 2;
  }
  // the two stationary points in right ascension, and the loop between them
  var ST1 = root(function (t) { return rates(t)[1]; }, JD_NOV10 + 20, JD_NOV10 + 40);
  var ST2 = root(function (t) { return rates(t)[1]; }, JD_NOV10 + 95, JD_NOV10 + 115);
  var LOOP_RA = wrap(skyAt(ST1).ra - skyAt(ST2).ra), LOOP_LAM = wrap(skyAt(ST1).lam - skyAt(ST2).lam);
  // the opposition (lambda - lambda_sun = 180) and the nearest approach
  var OPP = root(function (t) { var s = skyAt(t); return wrap(s.lam - s.sun - 180); }, JD_NOV10 + 50, JD_NOV10 + 80);
  var NEAR = root(function (t) { return skyAt(t + 0.01).r - skyAt(t - 0.01).r; }, JD_NOV10 + 50, JD_NOV10 + 80);
  function dayOf(t) { return Math.floor(t - JD_NOV10); }   // the day of t, counted from 10 November 2024 (0 h)

  // the turn of the still: the direction from the Sun to Mars on 13 January 2025 points up the page
  var ANG = Math.PI / 2 - Math.atan2(MY[I0], MX[I0]), CA = Math.cos(ANG), SA = Math.sin(ANG);
  function turn(v) { return [CA * v[0] - SA * v[1], SA * v[0] + CA * v[1]]; }
  // the page (px) of a point of the drawing, from the map of the still (pt)
  function X(x) { return S * (91.578 + 66.12 * x); }
  function Y(y) { return S * (217.05 - 66.12 * y); }
  // the longitude at the middle of the band: the middle of the range of the nine places
  var LAM9 = IDX.map(function (i) { return skyAt(JD0 + 2 * i).lam; });
  var LC = 0.5 * (Math.max.apply(null, LAM9) + Math.min.apply(null, LAM9));
  function band(s) { return [-(s.lam - LC) * KX, YB + (s.bet - 3.0) * KY]; }
  function stop(e, m) { var d = [m[0] - e[0], m[1] - e[1]], k = (YS - e[1]) / d[1]; return [e[0] + k * d[0], e[1] + k * d[1]]; }

  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2, extra) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"' +
      (extra || "") + "/>";
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function circ(c, x, y, r, extra) {
    return '<circle class="' + c + '" cx="' + f(x) + '" cy="' + f(y) + '" r="' + f(r) + '"' + (extra || "") + "/>";
  }
  function poly(c, pts, extra) {
    return '<polyline class="' + c + '" points="' + pts.map(function (p) { return f(X(p[0])) + "," + f(Y(p[1])); })
      .join(" ") + '"' + (extra || "") + "/>";
  }
  function sw(w) { return ' style="stroke-width:' + f(w * S) + '"'; }
  function date(n) {
    var d = new Date(Date.UTC(2024, 10, 10 + n));
    return [d.getUTCDate() + " " + EN[d.getUTCMonth()] + " " + d.getUTCFullYear(),
      d.getUTCDate() + " tháng " + (d.getUTCMonth() + 1) + " năm " + d.getUTCFullYear()];
  }
  function num(x, k, comma) { var s = x.toFixed(k); return comma ? s.replace(".", ",") : s; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var t = JD_NOV10 + v.day, e = earth(t), m = mars(t), s = sky(e, m), r = rates(t), dt = date(v.day);
      var say = v.day === dayOf(ST1) || v.day === dayOf(ST2) ? "still" : v.day === dayOf(OPP) ? "opposition" :
        v.day === dayOf(NEAR) ? "nearest" : r[0] < 0 ? "west" : "east";
      return {
        lam: s.lam, bet: s.bet, ra: s.ra, rate: r[0], rate_ra: r[1], dist: s.r, elong: mod360(s.lam - s.sun),
        rE: Math.hypot(e[0], e[1], e[2]), rM: Math.hypot(m[0], m[1], m[2]), vE: speed(earth, t), vM: speed(mars, t),
        loop_ra: LOOP_RA, loop_lam: LOOP_LAM, loop_days: dayOf(ST2) - dayOf(ST1), st1: dayOf(ST1), st2: dayOf(ST2),
        opp: dayOf(OPP), near: dayOf(NEAR), date_en: dt[0], date_vi: dt[1],
        west_en: num(Math.abs(r[0]), 3, false), west_vi: num(Math.abs(r[0]), 3, true), say: say,
      };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + f(W) + '" height="' + f(H) + '"/>'];
      var i, n, k;
      // the Sun, with its rays
      out.push(circ("dot-a", X(0), Y(0), 4.63 * S));
      for (k = 0; k < 8; k++) {
        var a = k * Math.PI / 4, r0 = 6.94 * S, r1 = 10.25 * S;
        out.push(ln("path", X(0) + r0 * Math.cos(a), Y(0) - r0 * Math.sin(a), X(0) + r1 * Math.cos(a),
          Y(0) - r1 * Math.sin(a), sw(0.8)));
      }
      // the name of the Sun beside it, so that the date at the bottom has its own room
      out.push(tx("lab", X(0) + 12.9 * S, Y(0) + 3 * S, vi ? "Mặt Trời" : "Sun", "start"));
      // the two orbits, from the rows of the still
      var oe = [], om = [];
      for (i = IDX[0] - 6; i < IDX[8] + 7; i++) { oe.push(turn(row(EX, EY, EZ, i))); om.push(turn(row(MX, MY, MZ, i))); }
      out.push(poly("line", oe, sw(0.5)), poly("line", om, sw(0.5)));
      out.push(tx("lab", 31.7 * S, 209.8 * S, vi ? "Trái Đất" : "Earth", "start"));
      out.push(tx("lab", 3 * S, 135.4 * S, vi ? "Sao Hỏa" : "Mars", "start"));   // left of the line of sight 9
      // the nine places and their lines of sight
      IDX.forEach(function (i, j) {
        var e = turn(row(EX, EY, EZ, i)), mm = turn(row(MX, MY, MZ, i)), q = stop(e, mm);
        out.push(ln(j === 4 ? "path" : "muted", X(e[0]), Y(e[1]), X(q[0]), Y(q[1]), sw(j === 4 ? 0.5 : 0.4)));
        out.push(circ("dot", X(e[0]), Y(e[1]), 2.31 * S), circ("dot-a", X(mm[0]), Y(mm[1]), 2.65 * S));
        out.push(tx("lab", X(e[0]), Y(e[1]) + 10.1 * S, String(j + 1)));
      });
      // the sky band: the frame, the path of Mars among the stars, the nine places
      var x0 = -1.35, x1 = 1.35;
      out.push('<rect class="muted" x="' + f(X(x0)) + '" y="' + f(Y(YB + 0.4)) + '" width="' + f(X(x1) - X(x0)) +
        '" height="' + f(Y(YB - 0.4) - Y(YB + 0.4)) + '"' + sw(0.4) + "/>");
      var run = [];
      for (k = 2 * (IDX[0] - 4); k <= 2 * (IDX[8] + 4); k++) run.push(band(skyAt(JD0 + k)));
      out.push(poly("path", run, sw(1)));
      var p = run[run.length - 1], p0 = run[run.length - 2], ux = X(p[0]) - X(p0[0]), uy = Y(p[1]) - Y(p0[1]);
      var L = Math.hypot(ux, uy); ux /= L; uy /= L;
      var hx = X(p[0]) + 1.6 * S * ux, hy = Y(p[1]) + 1.6 * S * uy, hl = 3.8 * S, hw = 1.75 * S;
      out.push('<polygon class="fill-a" points="' + f(hx) + "," + f(hy) + " " + f(hx - hl * ux - hw * uy) + "," +
        f(hy - hl * uy + hw * ux) + " " + f(hx - 0.42 * hl * ux) + "," + f(hy - 0.42 * hl * uy) + " " +
        f(hx - hl * ux + hw * uy) + "," + f(hy - hl * uy - hw * ux) + '"/>');
      IDX.forEach(function (i, j) {
        var q = band(skyAt(JD0 + 2 * i)), x = X(q[0]), y = Y(q[1]);
        out.push(circ("dot-a", x, y, 1.59 * S));
        if (j === 0) out.push(tx("lab", x, y - 6.2 * S, "1"));   // above its dot and ring, clear of the frame
        else if (j === 2) out.push(tx("lab", x - 4.5 * S, y + 3 * S, "3", "end"));
        else if (j === 7) out.push(tx("lab", x + 4.5 * S, y + 3 * S, "8", "start"));
        else out.push(tx("lab", x, y + 9.6 * S, String(j + 1)));
      });
      out.push(tx("num", X(x0) + 2 * S, 12.26 * S, vi ? "đông" : "east", "start"));
      out.push(tx("num", X(x1) - 2 * S, 12.26 * S, vi ? "tây" : "west", "end"));
      out.push(tx("num", X(0), 9.71 * S, vi ? "bầu trời nhìn từ Trái Đất" : "the sky seen from the Earth"));

      // the date of the slider: the Earth and Mars, the line of sight, and Mars on the band
      var tt = JD_NOV10 + v.day, e = turn(earth(tt)), mm = turn(mars(tt)), q = stop(e, mm), b = band(skyAt(tt));
      out.push(ln("path", X(e[0]), Y(e[1]), X(q[0]), Y(q[1]), sw(0.9)));
      out.push(circ("dot", X(e[0]), Y(e[1]), 2.31 * S), circ("dot-a", X(mm[0]), Y(mm[1]), 2.65 * S));
      out.push(circ("path", X(e[0]), Y(e[1]), 4.6 * S, sw(0.6)), circ("path", X(mm[0]), Y(mm[1]), 4.9 * S, sw(0.6)));
      out.push(circ("dot-a", X(b[0]), Y(b[1]), 2.2 * S), circ("path", X(b[0]), Y(b[1]), 3.9 * S, sw(0.6)));
      out.push(tx("lab a", X(1.35), 232 * S, vi ? m.date_vi : m.date_en, "end"));
      return out.join("");
    },
  };
})());
