/* A1, chapter 3, fig:kep-lab-results. The simulated readings of the lab lab:kep-jupiter-mass, as the still program
   figs/A1/a1-03-lab-results.py: the distance u of Ganymede from the centre of Jupiter, in diameters of Jupiter, east
   positive, on the nine nights of 7 to 15 February 2027 at 15:00 UT (22:00 in Hanoi), the sine
   u = A sin(2 pi t/T + phi) fitted to them (solid), and the positions of JPL Horizons (dashed). The readings are not
   measurements: they are the Horizons positions plus a normal error of 0.3 diameter, rounded to 0.1.
   The reader sets a time, every 3 hours from 6 February 15:00 UT to 16 February 03:00 UT, and a trial period T. A
   strip below the plot shows the four large moons at that time on the line through Jupiter, east on the left, as
   the sketch of fig:kep-lab-setup (b), so that the reader can name the moons on a night of the lab; a moon within
   1.5 diameters of Jupiter, in its glare, is an open circle, as in fig:kep-galileo. For the trial T the model fits
   A and phi by least squares, as the still does for each T of its grid, and gives the scatter s of the readings
   about the sine (three parameters fitted), the uncertainties of A and T from s through the Jacobian of the model,
   the radius a = A D_J of the orbit and the mass M = 4 pi^2 a^3/(G T^2) of Jupiter. The model also searches the
   grid of the still, T from 5 to 10 days in steps of 0.001 day, for the least sum of squares: 7.155 days.
   The data below are the extract data/A1/horizons-sky/extract/jupiter-moons-2027.csv: for each moon, every 3 hours
   from day 6.625 to day 16.125 of February 2027 (UT), u = sign(x) hypot(x, y)/D, with x east and y north of the
   centre of Jupiter in seconds of arc and D the angular diameter of Jupiter at 00:00 UT of that day, rounded to
   0.0001 diameter; and the angular diameters D (arcsec) at 00:00 UT of 6 to 16 February.
   At the start values, 11 February 15:00 UT and T = 7.155 days, the plot is the still, with a cursor at the time,
   and the strip is the sketch of fig:kep-lab-setup (b). */
phbFigure("jupiter-moons", (function () {
  var S = 1.375;                                          // px of this drawing in a point of the still
  var W = 377.99 * S, H = 215 * S;
  var DAT = {
// 77 rows from day 6.625 to 16.125
  IO: [-.5362, -1.7350, -2.5957, -2.9520, -2.7397, -2.0013, -.8795, .4116, 1.6225, 2.5205, 2.9292, 2.7654, 2.0597,
    .9489, -.3497, -1.5786, -2.4998, -2.9358, -2.8052, -2.1352, -1.0567, .2256, 1.4624, 2.4180, 2.9045, 2.8243,
    2.1903, 1.1256, -.1621, -1.4156, -2.3938, -2.9071, -2.8590, -2.2613, -1.2304, .0421, 1.2959, 2.3054, 2.8678,
    2.8709, 2.3114, 1.2975, .0351, -1.2471, -2.2783, -2.8668, -2.9012, -2.3778, -1.3986, -.1530, 1.1245, 2.1838,
    2.8197, 2.9061, 2.4232, 1.4641, .2178, -1.0732, -2.1531, -2.8150, -2.9321, -2.4852, -1.5620, -.3402, .9479,
    2.0523, 2.7592, 2.9294, 2.5252, 1.6249, .4053, -.8951, -2.0195, -2.7509, -2.9501, -2.5823, -1.7185],
  EU: [1.0350, .0744, -1.0192, -1.9931, -2.8720, -3.6117, -4.1750, -4.5335, -4.6682, -4.5714, -4.2470, -3.7096,
    -2.9877, -2.1164, -1.1399, -.1260, .9392, 1.9310, 2.8286, 3.5871, 4.1711, 4.5526, 4.7143, 4.6493, 4.3616, 3.8657,
    3.1856, 2.3537, 1.4103, .4036, -.6377, -1.6351, -2.5555, -3.3522, -3.9854, -4.4230, -4.6424, -4.6318, -4.3905,
    -3.9301, -3.2732, -2.4525, -1.5095, -.4940, .5592, 1.5722, 2.5099, 3.3247, 3.9770, 4.4360, 4.6805, 4.7003,
    4.4942, 4.0734, 3.4584, 2.6788, 1.7719, .7819, -.2606, -1.2697, -2.2247, -3.0723, -3.7704, -4.2837, -4.5859,
    -4.6611, -4.5044, -4.1243, -3.5367, -2.7721, -1.8691, -.8739, .1831, 1.2027, 2.1740, 3.0400, 3.7566],
  GA: [-6.8778, -7.1619, -7.3590, -7.4646, -7.4818, -7.4084, -7.2455, -6.9951, -6.6603, -6.2454, -5.7553, -5.1948,
    -4.5733, -3.8970, -3.1740, -2.4130, -1.6232, -.8144, -.0475, .8267, 1.6353, 2.4249, 3.1855, 3.9080, 4.5838,
    5.2046, 5.7629, 6.2515, 6.6654, 6.9992, 7.2486, 7.4107, 7.4833, 7.4655, 7.3573, 7.1600, 6.8758, 6.5080, 6.0611,
    5.5403, 4.9520, 4.3033, 3.6020, 2.8570, 2.0768, 1.2715, .4518, -.3798, -1.1999, -2.0069, -2.7894, -3.5384,
    -4.2437, -4.8972, -5.4908, -6.0175, -6.4708, -6.8452, -7.1363, -7.3420, -7.4572, -7.4819, -7.4160, -7.2604,
    -7.0171, -6.6892, -6.2807, -5.7983, -5.2445, -4.6278, -3.9556, -3.2361, -2.4779, -1.6901, -.8826, -.0766, .7578],
  CA: [-6.4951, -5.9501, -5.3918, -4.8202, -4.2395, -3.6495, -3.0515, -2.4469, -1.8374, -1.2249, -.6142, -.1279,
    .6487, 1.2597, 1.8720, 2.4813, 3.0856, 3.6835, 4.2734, 4.8534, 5.4235, 5.9819, 6.5272, 7.0583, 7.5740, 8.0732,
    8.5548, 9.0168, 9.4600, 9.8826, 10.2835, 10.6621, 11.0174, 11.3487, 11.6552, 11.9362, 12.1911, 12.4193, 12.6202,
    12.7935, 12.9386, 13.0554, 13.1434, 13.2033, 13.2333, 13.2342, 13.2059, 13.1484, 13.0618, 12.9463, 12.8021,
    12.6312, 12.4305, 12.2021, 11.9464, 11.6641, 11.3558, 11.0221, 10.6637, 10.2834, 9.8781, 9.4505, 9.0018, 8.5328,
    8.0446, 7.5382, 7.0149, 6.4775, 5.9234, 5.3560, 4.7764, 4.1861, 3.5864, 2.9787, 2.3645, 1.7461, 1.1241],
  DIAM: [45.17, 45.183, 45.194, 45.201, 45.205, 45.205, 45.202, 45.196, 45.187, 45.174, 45.158],
  };
  var D0 = 6.625, DSTEP = 0.125;                          // the first time of the data and the step (days)
  var NIGHTS = [], READ = [-6.5, -1.7, 4.5, 7.6, 5.1, -1.2, -6.4, -6.8, -2.7], TT = [], i;
  for (i = 0; i < 9; i++) { NIGHTS.push(7 + i + 15 / 24); TT.push(6 + i); }   // t from 1 February 15:00 UT
  var DJ = 142984e3, G = 6.674e-11;                       // the diameter of Jupiter (m) and G (SI)

  // least squares of A sin(wt + phi) = cs sin wt + cc cos wt on the nine readings, for the period T
  function fitAt(T) {
    var w = 2 * Math.PI / T, ss = 0, sc = 0, cc = 0, ys = 0, yc = 0, k, s, c;
    for (k = 0; k < 9; k++) {
      s = Math.sin(w * TT[k]); c = Math.cos(w * TT[k]);
      ss += s * s; sc += s * c; cc += c * c; ys += READ[k] * s; yc += READ[k] * c;
    }
    var det = ss * cc - sc * sc, bs = (ys * cc - yc * sc) / det, bc = (yc * ss - ys * sc) / det, rss = 0;
    for (k = 0; k < 9; k++) {
      var r = READ[k] - bs * Math.sin(w * TT[k]) - bc * Math.cos(w * TT[k]);
      rss += r * r;
    }
    return { A: Math.hypot(bs, bc), phi: Math.atan2(bc, bs), rss: rss };
  }
  // the grid of the still: T from 5.000 to 9.999 days
  var TB = 5, RB = Infinity;
  for (i = 0; i < 5000; i++) {
    var Tg = 5 + i * 0.001, rg = fitAt(Tg).rss;
    if (rg < RB) { RB = rg; TB = Tg; }
  }
  var SB = Math.sqrt(RB / 6);

  // the covariance of (A, T, phi): s^2 (J^T J)^-1, with the Jacobian J of the model at the nine times
  function cov(A, T, phi, s2) {
    var m = [[0, 0, 0], [0, 0, 0], [0, 0, 0]], k, p, q;
    for (k = 0; k < 9; k++) {
      var x = 2 * Math.PI * TT[k] / T + phi, j = [Math.sin(x), -A * Math.cos(x) * 2 * Math.PI * TT[k] / (T * T),
        A * Math.cos(x)];
      for (p = 0; p < 3; p++) for (q = 0; q < 3; q++) m[p][q] += j[p] * j[q];
    }
    var a = m[0][0], b = m[0][1], c = m[0][2], d = m[1][1], e = m[1][2], f = m[2][2];
    var det = a * (d * f - e * e) - b * (b * f - c * e) + c * (b * e - c * d);
    return { AA: s2 * (d * f - e * e) / det, TT: s2 * (a * f - c * c) / det };
  }

  function f(x) { return Number(x).toFixed(2); }
  function num(x, n, vi) {
    var s = Math.abs(x).toFixed(n);
    if (vi) s = s.replace(".", ",");
    return (x < 0 && Number(s.replace(",", ".")) !== 0 ? "\u2212" : "") + s;
  }
  function pad(h) { return (h < 10 ? "0" : "") + h + ":00"; }
  // the time: "11 February 2027, 15:00 UT (22:00 in Hanoi)"
  function dates(d) {
    var day = Math.floor(d + 1e-9), h = Math.round((d - day) * 24), hk = h + 7;
    var en = day + " February 2027, " + pad(h) + " UT (";
    var vi = "Ngày " + day + " tháng 2 năm 2027, " + pad(h) + " UT (";
    if (hk < 24) { en += pad(hk) + " in Hanoi)"; vi += pad(hk) + " ở Hà Nội)"; }
    else {
      en += pad(hk - 24) + " on " + (day + 1) + " February in Hanoi)";
      vi += pad(hk - 24) + " ngày " + (day + 1) + " tháng 2 ở Hà Nội)";
    }
    return [en, vi];
  }
  var MOONS = [["Io", "IO", "uI"], ["Europa", "EU", "uE"], ["Ganymede", "GA", "uG"], ["Callisto", "CA", "uC"]];

  // the frame of the still (pt): days 6.6 to 16.2 across, u from -9.5 to 9.5 up
  function X(d) { return S * (17.035 + 35.407 * (d - 6.6)); }
  function Y(u) { return S * (136.79 - 6.1078 * (u + 9.5)); }
  // the strip (pt): east on the left, 12.2 pt for a diameter of Jupiter
  var XS0 = 187.0, KS = 12.2, YS = 200;
  function XS(u) { return S * (XS0 - KS * u); }
  function ln(c, x1, y1, x2, y2, extra) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"' +
      (extra || "") + "/>";
  }
  function tx(c, x, y, s, anchor, extra) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '"' +
      (extra || "") + ">" + s + "</text>";
  }
  function circ(c, x, y, r, extra) {
    return '<circle class="' + c + '" cx="' + f(x) + '" cy="' + f(y) + '" r="' + f(r) + '"' + (extra || "") + "/>";
  }
  function sw(w, dash) { return ' style="stroke-width:' + f(w * S) + (dash ? ";stroke-dasharray:" + dash : "") + '"'; }
  function poly(c, pts, extra) {
    return '<polyline class="' + c + '" points="' +
      pts.map(function (p) { return f(p[0]) + "," + f(p[1]); }).join(" ") + '"' + (extra || "") + "/>";
  }
  function arrow(x, y, ux, uy) {
    var l = 3.4 * S, w = 0.94 * S;
    return '<polygon class="fill-ink" points="' + f(x) + "," + f(y) + " " + f(x - l * ux * 0.76 - w * uy) + "," +
      f(y - l * uy * 0.76 + w * ux) + " " + f(x - 0.5 * l * ux) + "," + f(y - 0.5 * l * uy) + " " +
      f(x - l * ux * 0.76 + w * uy) + "," + f(y - l * uy * 0.76 - w * ux) + '"/>';
  }

  return {
    view: "0 0 " + f(W) + " " + f(H),
    model: function (v) {
      var k = Math.round((v.day - D0) / DSTEP), m = {}, n;
      k = Math.max(0, Math.min(DAT.GA.length - 1, k));
      var en = [], vi = [];
      MOONS.forEach(function (mo, j) {
        var u = DAT[mo[1]][k], e, w;
        m[mo[2]] = u;
        if (Math.abs(u) < 0.5) {
          e = mo[0] + " in front of the disk or behind it";
          w = mo[0] + " ở trước hoặc sau đĩa";
        } else {
          e = mo[0] + " " + Math.abs(u).toFixed(1) + (u > 0 ? " east" : " west");
          w = mo[0] + " " + Math.abs(u).toFixed(1).replace(".", ",") +
            (u > 0 ? " về phía đông" : " về phía tây");
        }
        en.push(e); vi.push(w);
      });
      m.moons_en = en.slice(0, 3).join(", ") + " and " + en[3] + ", in diameters of Jupiter";
      m.moons_vi = vi.slice(0, 3).join(", ") + " và " + vi[3] + ", tính bằng đường kính Sao Mộc";
      var ds = dates(D0 + k * DSTEP);
      m.date_en = ds[0]; m.date_vi = ds[1];
      m.diam = DAT.DIAM[Math.floor(D0 + k * DSTEP + 1e-9) - 6];
      m.rec_en = ""; m.rec_vi = "";
      for (n = 0; n < 9; n++) {
        if (Math.abs(D0 + k * DSTEP - NIGHTS[n]) < 1e-6) {
          m.read = READ[n];
          m.rec_en = " The sample record has u = " + num(READ[n], 1, false) + " for Ganymede at this hour.";
          m.rec_vi = " Bản ghi mẫu có u = " + num(READ[n], 1, true) + " cho Ganymede vào giờ này.";
        }
      }
      // the fit for the trial period, its uncertainties and the mass
      var F = fitAt(v.T), s2 = F.rss / 6, C = cov(F.A, v.T, F.phi, s2);
      var am = F.A * DJ, M = 4 * Math.PI * Math.PI * am * am * am / (G * Math.pow(v.T * 86400, 2));
      var uA = Math.sqrt(C.AA), uT = Math.sqrt(C.TT), fM = Math.hypot(3 * uA / F.A, 2 * uT / v.T);
      m.A = F.A; m.phi = F.phi; m.rss = F.rss; m.s = Math.sqrt(s2); m.uA = uA; m.uT = uT;
      m.a = am; m.M = M / 1e27; m.uM = fM * M / 1e27; m.fM = fM;
      m.uFit = F.A * Math.sin(2 * Math.PI * (D0 + k * DSTEP - (1 + 15 / 24)) / v.T + F.phi);
      m.Tb = TB; m.sb = SB;
      [["T", v.T, 3], ["uA", uA, 2], ["uT", uT, 3], ["a", am / 1e9, 3], ["uM", fM * M / 1e27, 2], ["fM", fM, 3],
        ["Tb", TB, 3], ["s0", SB, 2]].forEach(function (q) {
        m[q[0] + "_en"] = num(q[1], q[2], false); m[q[0] + "_vi"] = num(q[1], q[2], true);
      });
      m.say = Math.abs(v.T - TB) < 5e-4 ? "best" : "trial";
      return m;
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + f(W) + '" height="' + f(H) + '"/>'];
      var d = D0 + Math.round((v.day - D0) / DSTEP) * DSTEP, j;
      // the axes, the ticks and their numbers, as the still
      out.push(ln("axis", X(6.6), Y(-9.5), S * 372.84, Y(-9.5), sw(0.5)), arrow(S * 374.61, Y(-9.5), 1, 0));
      out.push(ln("axis", X(6.6), Y(-9.5), X(6.6), S * 8.07, sw(0.5)), arrow(X(6.6), S * 6.22, 0, -1));
      for (j = 7; j <= 16; j++) {      // 16 too, since the cursor goes to 16.1
        out.push(ln("tick", X(j), Y(-9.5) - 1.5 * S, X(j), Y(-9.5) + 1.5 * S, sw(0.5)));
        out.push(tx("num", X(j), 145.93 * S, String(j)));
      }
      for (j = -8; j <= 8; j += 4) {
        out.push(ln("tick", X(6.6) - 1.5 * S, Y(j), X(6.6) + 1.5 * S, Y(j), sw(0.5)));
        out.push(tx("num", 12.74 * S, Y(j) + 2.36 * S, num(j, 0, false), "end"));
      }
      out.push(tx("lab", 22.68 * S, 7.41 * S, '<tspan class="it">u</tspan>', "start"));
      out.push(tx("lab", X(11.4), 158.73 * S, vi ? "tháng 2 năm 2027 (UT)" : "February 2027 (UT)"));
      out.push(ln("muted", X(6.6), Y(0), X(16.2), Y(0), sw(0.4)));
      // the fitted sine for the trial T, the positions of Horizons and the readings with bars of +-s
      var pts = [];
      for (j = 0; j <= 400; j++) {
        var x = 6.6 + 9.6 * j / 400;
        var yf = m.A * Math.sin(2 * Math.PI * (x - (1 + 15 / 24)) / v.T + m.phi);
        pts.push([X(x), Y(Math.max(-9.5, Math.min(9.5, yf)))]);
      }
      out.push(poly("path", pts, sw(1.4)));
      out.push(poly("line", DAT.GA.map(function (u, k) { return [X(D0 + k * DSTEP), Y(u)]; }),
        sw(0.6, f(2.39 * S) + " " + f(1.79 * S))));
      for (j = 0; j < 9; j++) {
        out.push(ln("line", X(NIGHTS[j]), Y(READ[j] - m.s), X(NIGHTS[j]), Y(READ[j] + m.s), sw(0.7)));
        out.push(circ("dot", X(NIGHTS[j]), Y(READ[j]), 1.89 * S));
      }
      // the cursor at the time, and a ring on Ganymede of Horizons
      out.push(ln("path", X(d), Y(9.5), X(d), Y(-9.5), sw(0.6)));
      out.push(circ("path", X(d), Y(m.uG), 3.6 * S, sw(0.8)));
      out.push(tx("lab", 206 * S, 32.15 * S,   // left of the cursor at the late dates, above the curves for every T
        vi ? "khớp (nét liền), Horizons (nét đứt)" :
        "fit (solid), Horizons (dashed)", "start"));
      // the strip: the line of the moons, east on the left, with a ruler in diameters of Jupiter
      out.push(tx("lab", XS0 * S, 174 * S, vi ? m.date_vi : m.date_en));
      out.push(tx("lab", XS(14), 174 * S, vi ? "đông" : "east", "start", ' style="fill:var(--ink-3, #6b6b6b)"'));
      out.push(tx("lab", XS(-14), 174 * S, vi ? "tây" : "west", "end", ' style="fill:var(--ink-3, #6b6b6b)"'));
      out.push(ln("muted", XS(14), YS * S, XS(-14), YS * S, sw(0.4)));
      for (j = -14; j <= 14; j += 2) {
        out.push(ln("muted", XS(j), YS * S, XS(j), (YS + (j % 4 ? 1.6 : 2.8)) * S, sw(0.4)));
        if (j % 4 === 0 && j !== 0) out.push(tx("num", XS(j), (YS + 10) * S, String(Math.abs(j))));
      }
      out.push(circ("ground", XS(0), YS * S, 0.5 * KS * S, sw(0.6)));
      // the moons, and their names in one of two rows above the line; a name sits over its moon or beside it on
      // the side away from Jupiter, and keeps clear of the disk and of the other names (for all 77 times of the
      // data some place is free, so the last fallback is never used)
      var ms = MOONS.map(function (mo) {
        return { n: mo[0], u: m[mo[2]], x: XS(m[mo[2]]), g: mo[0] === "Ganymede" };
      });
      var BASE = [YS - 7.5, YS - 16.5], used = [[], []], disk = [(XS0 - 7.1) * S, (XS0 + 7.1) * S];
      function hits(r, a, b) {
        if (r === 0 && b > disk[0] && a < disk[1]) return true;
        return used[r].some(function (q) { return b + 2 * S > q[0] && a < q[1] + 2 * S; });
      }
      ms.slice().sort(function (p, q) { return Math.abs(p.u) - Math.abs(q.u); }).forEach(function (p) {
        var w = (4.3 * p.n.length + 3) * S, east = p.x < XS0 * S, cand = [], r, best = null, k;
        var side = east ? Math.min(p.x + 2 * S, disk[0]) - w : Math.max(p.x - 2 * S, disk[1]);
        if (Math.abs(p.u) < 0.6) cand.push([1, p.x - w / 2]);    // a moon on the disk: its name above the disk
        for (r = 0; r < 2; r++) cand.push([r, p.x - w / 2], [r, side]);
        for (k = 0; k < cand.length && !best; k++) {
          var x0 = Math.max(2 * S, Math.min(W - 2 * S - w, cand[k][1]));
          if (!hits(cand[k][0], x0, x0 + w)) best = [cand[k][0], x0];
        }
        if (!best) best = [0, Math.max(2 * S, Math.min(W - 2 * S - w, p.x - w / 2))];
        used[best[0]].push([best[1], best[1] + w]);
        p.lx = best[1] + w / 2; p.ly = BASE[best[0]] * S;
      });
      ms.forEach(function (p) {
        var hollow = Math.abs(p.u) < 1.5;
        out.push(hollow ? circ(p.g ? "path" : "line", p.x, YS * S, 1.8 * S,
          ' style="fill:var(--paper, #fff);stroke-width:' + f(0.6 * S) + '"') :
          circ(p.g ? "dot-a" : "dot", p.x, YS * S, 1.8 * S));
        out.push(tx("lab", p.lx, p.ly, p.n, "middle", p.g ? ' style="fill:var(--accent, #a1381b)"' : ""));
      });
      return out.join("");
    },
  };
})());
