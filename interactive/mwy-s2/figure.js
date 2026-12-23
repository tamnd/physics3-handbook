/* A1, chapter 10, fig:mwy-s-stars, moving: the S-stars going round Sgr A*. The elements are those of Table 3 of
   gillessen2017 (data/A1/gravity-s2, the still figure figs/A1/a1-10-s-stars.py): a (arcsec), e, i, Omega, omega
   (degrees), the time of pericentre tp and the period P (years). The position of a star at the time t is found from
   Kepler's equation E - e sin E = 2 pi (t - tp) / P, solved by Newton's method from E = M + 0.85 e sign(sin M)
   (Danby), and put on the sky with the Thiele-Innes constants, as figs/A1/_a1_10c.py does:
     X = cos E - e,  Y = sqrt(1 - e^2) sin E,  RA = a (B X + G Y),  Dec = a (A X + F Y),
   east (larger RA) to the left and north up. At the distance 8.3 kpc of the chapter 1 arcsec is 8300 au, and the
   mass of S2, (a in au)^3 / P^2 = (0.1255 x 8300)^3 / 16.00^2 = 4.41 million solar masses. For S2 the model gives
   its distance r = a (1 - e cos E) from Sgr A* in au and its speed from the vis-viva law,
   v^2 = G M (2 / r - 1 / a), with G M = 4 pi^2 a^3 / P^2 in au^3/yr^2 and 1 au/yr = 4.74047 km/s. At pericentre
   (2018.33) r = 121 au and v = 7810 km/s; at apocentre (2010.33) r = 1962 au and v = 480 km/s. On the left the
   map, with the orbits thin and, if the reader asks for it, the path of each star over the last two years; on the
   right the distance of S2 against time from 2000 to 2030, with the time of the slider. */
phbFigure("mwy-s2", (function () {
  var W = 640, H = 330;
  var CX = 168, CY = 120, K = 480;                       // Sgr A* on the map (px) and px per arcsec
  var X0 = 400, X1 = 620, YT = 40, YB = 270;             // the graph of r(t) (px)
  var T0 = 2000, T1 = 2030, RMAX = 2000;
  var AU_PER_AS = 8300, KMS = 4.74047;                   // au per arcsec at 8.3 kpc; km/s per au/yr
  // name: a (arcsec), e, i, Omega, omega (degrees), tp, P (yr), gillessen2017 Table 3
  var STARS = [
    ["S2", 0.1255, 0.8839, 134.18, 226.94, 65.51, 2002.33, 16.00],
    ["S38", 0.1416, 0.8201, 171.10, 101.06, 17.99, 2003.19, 19.20],
    ["S55", 0.1078, 0.7209, 150.10, 325.50, 331.50, 2009.34, 12.80],
    ["S21", 0.2190, 0.7640, 58.80, 259.64, 166.40, 2027.40, 37.00],
    ["S18", 0.2379, 0.4710, 110.67, 49.11, 349.46, 1993.86, 41.90],
    ["S13", 0.2641, 0.4250, 24.70, 74.50, 245.20, 2004.86, 49.00],
  ];
  var RAD = Math.PI / 180;
  var ORB = STARS.map(function (s) {
    var i = s[3] * RAD, Om = s[4] * RAD, om = s[5] * RAD;
    return {
      name: s[0], a: s[1], e: s[2], tp: s[6], P: s[7],
      A: Math.cos(om) * Math.cos(Om) - Math.sin(om) * Math.sin(Om) * Math.cos(i),
      B: Math.cos(om) * Math.sin(Om) + Math.sin(om) * Math.cos(Om) * Math.cos(i),
      F: -Math.sin(om) * Math.cos(Om) - Math.cos(om) * Math.sin(Om) * Math.cos(i),
      G: -Math.sin(om) * Math.sin(Om) + Math.cos(om) * Math.cos(Om) * Math.cos(i),
    };
  });
  var S2 = ORB[0];
  var A_AU = S2.a * AU_PER_AS, GM = 4 * Math.PI * Math.PI * Math.pow(A_AU, 3) / (S2.P * S2.P);

  function kepler(m, e) {
    m = m - 2 * Math.PI * Math.floor((m + Math.PI) / (2 * Math.PI));
    var E = m + 0.85 * e * (Math.sin(m) >= 0 ? 1 : -1);
    for (var k = 0; k < 50; k++) E -= (E - e * Math.sin(E) - m) / (1 - e * Math.cos(E));
    return E;
  }
  function anomaly(o, t) { return kepler(2 * Math.PI * (t - o.tp) / o.P, o.e); }
  function skyE(o, E) {                                  // (RA, Dec) in arcsec
    var X = Math.cos(E) - o.e, Y = Math.sqrt(1 - o.e * o.e) * Math.sin(E);
    return [o.a * (o.B * X + o.G * Y), o.a * (o.A * X + o.F * Y)];
  }
  function r_au(t) { return A_AU * (1 - S2.e * Math.cos(anomaly(S2, t))); }

  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function circ(c, x, y, r) { return '<circle class="' + c + '" cx="' + f(x) + '" cy="' + f(y) + '" r="' + f(r) + '"/>'; }
  function pathd(c, pts) {
    var d = pts.map(function (p, i) { return (i ? "L" : "M") + f(p[0]) + " " + f(p[1]); }).join("");
    return '<path class="' + c + '" d="' + d + '"/>';
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function mark(s, vi) { return vi ? s.replace(".", ",") : s; }
  function map(p) { return [CX - p[0] * K, CY - p[1] * K]; }   // east to the left, north up
  function X(y) { return X0 + (y - T0) / (T1 - T0) * (X1 - X0); }
  function Y(r) { return YB - r / RMAX * (YB - YT); }
  var FIXED = null;                                      // the orbits and the curve r(t), the same for every t
  function fixed() {
    if (FIXED) return FIXED;
    var out = [], k;
    ORB.forEach(function (o) {
      var pts = [];
      for (k = 0; k <= 360; k++) pts.push(map(skyE(o, 2 * Math.PI * k / 360)));
      out.push(pathd("muted", pts));
    });
    var pr = [];
    for (k = 0; k <= 1500; k++) pr.push([X(T0 + k * (T1 - T0) / 1500), Y(r_au(T0 + k * (T1 - T0) / 1500))]);
    FIXED = { orbits: out.join(""), curve: pathd("path", pr) };
    return FIXED;
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var E = anomaly(S2, v.t), r = A_AU * (1 - S2.e * Math.cos(E));
      var speed = Math.sqrt(GM * (2 / r - 1 / A_AU)) * KMS;
      var p = skyE(S2, E), sep = 1000 * Math.hypot(p[0], p[1]);
      var next = S2.tp + S2.P * Math.ceil((v.t - S2.tp) / S2.P);
      var rr = Math.round(r), vv = 10 * Math.round(speed / 10);
      return {
        r: r, v: speed, sep: sep, M: GM / (4 * Math.PI * Math.PI), next: next,
        r_en: rr + " au", r_vi: rr + " au", v_en: vv + " km/s", v_vi: vv + " km/s",
        c_en: mark((100 * speed / 299792.458).toFixed(1), false) + "%",
        c_vi: mark((100 * speed / 299792.458).toFixed(1), true) + "%",
        next_en: mark(next.toFixed(1), false), next_vi: mark(next.toFixed(1), true),
        say: r < 500 ? "near" : "far",
      };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], k;
      // the map: the orbits, the paths of the last two years, the stars and their names
      out.push(fixed().orbits);
      ORB.forEach(function (o, j) {
        if (v.trail >= 0.5) {
          var tr = [];
          for (k = 0; k <= 200; k++) tr.push(map(skyE(o, anomaly(o, v.t - 2 + 2 * k / 200))));
          out.push(pathd(j === 0 ? "path" : "line", tr));
        }
      });
      ORB.forEach(function (o, j) {
        var q = map(skyE(o, anomaly(o, v.t)));
        out.push(circ(j === 0 ? "dot-a" : "dot", q[0], q[1], j === 0 ? 4 : 3));
        out.push(tx(j === 0 ? "lab a" : "lab", q[0] + 6, q[1] - 5, o.name, "start"));
      });
      for (k = 0; k < 3; k++) {                          // Sgr A*, an asterisk
        var ang = (90 + 60 * k) * RAD;
        out.push(ln("line", CX - 5 * Math.cos(ang), CY - 5 * Math.sin(ang), CX + 5 * Math.cos(ang),
          CY + 5 * Math.sin(ang)));
      }
      out.push(tx("lab", CX + 8, CY + 15, "Sgr A*", "start"));
      out.push(ln("line", 30, H - 22, 30 + 0.1 * K, H - 22),
        tx("num", 30 + 0.05 * K, H - 28, mark("0.1″ = 830 au", vi)));
      out.push(ln("axis", 340, 64, 340, 34), ln("axis", 340, 64, 310, 64),
        tx("num", 340, 28, vi ? "B" : "N"), tx("num", 301, 67, vi ? "Đ" : "E"));
      out.push(tx("lab", 20, 26, (vi ? "năm " : "year ") + mark(v.t.toFixed(2), vi), "start"));

      // the distance of S2 from Sgr A* against time
      out.push(ln("axis", X0, YB, X1, YB), ln("axis", X0, YB, X0, YT - 8));
      [0, 1000, 2000].forEach(function (r) {
        out.push(ln("grid", X0, Y(r), X1, Y(r)), ln("tick", X0 - 4, Y(r), X0, Y(r)),
          tx("num", X0 - 7, Y(r) + 3, String(r), "end"));
      });
      [2000, 2010, 2020, 2030].forEach(function (y) {
        out.push(ln("tick", X(y), YB, X(y), YB + 4), tx("num", X(y), YB + 16, String(y)));
      });
      out.push(tx("num", (X0 + X1) / 2, YB + 34, vi ? "năm" : "year"));
      out.push(tx("num", X0, YT - 14, it("r") + " (au)", "start"));
      out.push(fixed().curve);
      out.push(ln("ref", X(v.t), YB, X(v.t), YT), circ("dot-a", X(v.t), Y(m.r), 4));
      return out.join("");
    },
  };
})());
