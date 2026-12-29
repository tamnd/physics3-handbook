/* M3, chapter 7, fig:rgd-wobbles. The phone of the chapter as a uniform box (171 g, 147.6 by 71.6 by 7.8 mm), spun
   at the rate Omega about one principal axis with the share eps of Omega about each of the other two, solved from
   @eq:rgd-euler with no torque by RK4 in steps of 1 ms, as _m3_07.spins. The model gives the three parts of omega at
   the time t, the period of the small swings about axes 1 and 3 (@eq:rgd-wobble), the growth rate lambda about axis 2
   (@eq:rgd-growth), and for axis 2 the first two zeros of omega_2 within 6 s. The plot draws the three parts against
   the time up to 6 s, with the time of the slider marked. At the start values (axis 2, 10 rad/s, 1 percent) it is
   the toss of the opening, fig:rgd-opening: the first flip at 0.94 s, the next 1.61 s later. */
phbFigure("rgd-tennis-racket", (function () {
  var PM = 0.171, PA = 0.1476, PB = 0.0716, PC = 0.0078;
  var MOM = [PM * (PB * PB + PC * PC) / 12, PM * (PA * PA + PC * PC) / 12, PM * (PA * PA + PB * PB) / 12];
  var H0 = 0.001, TMAX = 6, EVERY = 10;
  var W = 360, H = 210, X0 = 40, X1 = 348, YT = 18, YB = 170;
  function PX(s) { return X0 + (X1 - X0) * s / TMAX; }
  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function rhs(w) {
    return [(MOM[1] - MOM[2]) / MOM[0] * w[1] * w[2], (MOM[2] - MOM[0]) / MOM[1] * w[2] * w[0],
            (MOM[0] - MOM[1]) / MOM[2] * w[0] * w[1]];
  }
  function add(w, k, a) { return [w[0] + a * k[0], w[1] + a * k[1], w[2] + a * k[2]]; }
  function step(w) {
    var k1 = rhs(w), k2 = rhs(add(w, k1, H0 / 2)), k3 = rhs(add(w, k2, H0 / 2)), k4 = rhs(add(w, k3, H0));
    return [0, 1, 2].map(function (i) { return w[i] + H0 / 6 * (k1[i] + 2 * k2[i] + 2 * k3[i] + k4[i]); });
  }
  function start(v) {
    var w = [v.eps / 100 * v.om, v.eps / 100 * v.om, v.eps / 100 * v.om];
    w[v.axis - 1] = v.om;
    return w;
  }
  // the whole run to TMAX: omega every EVERY steps, omega at the step nearest t, and the zeros of omega_2
  function run(v) {
    var w = start(v), n = Math.round(TMAX / H0), nt = Math.round(v.t / H0), tr = [w], at = w, zs = [], i, u;
    for (i = 1; i <= n; i++) {
      u = step(w);
      if (w[1] * u[1] < 0) zs.push(H0 * (i - 1) - w[1] * H0 / (u[1] - w[1]));
      w = u;
      if (i === nt) at = w;
      if (i % EVERY === 0) tr.push(w);
    }
    return { tr: tr, at: at, zs: zs };
  }
  function rate(k) {               // Omega^2 times this is the square of the swing rate (negative: growth)
    var i = (k + 1) % 3, j = (k + 2) % 3;
    return (MOM[k] - MOM[i]) * (MOM[k] - MOM[j]) / (MOM[i] * MOM[j]);
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var r = run(v), q = rate(v.axis - 1), m = { w1: r.at[0], w2: r.at[1], w3: r.at[2], t: v.t };
      if (q > 0) {
        m.per = 2 * Math.PI / (v.om * Math.sqrt(q));
        m.say = "swing";
      } else {
        m.lam = v.om * Math.sqrt(-q);
        m.ef = 1 / m.lam;
        if (r.zs.length > 0) m.tf = r.zs[0];
        if (r.zs.length > 1) m.tb = r.zs[1] - r.zs[0];
        m.say = r.zs.length > 1 ? "flips" : "once";
      }
      return m;
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], k;
      var r = run(v), top = 1.1 * v.om;
      function PY(y) { return (YT + YB) / 2 - (YB - YT) / 2 * y / top; }
      for (k = 1; k <= 6; k++) out.push(ln("grid", PX(k), YT, PX(k), YB));
      out.push(ln("axis", X0, PY(0), X1 + 4, PY(0)), ln("axis", X0, YB, X0, YT - 4));
      [-1, 1].forEach(function (g) {
        out.push(ln("tick", X0 - 3, PY(g * v.om), X0, PY(g * v.om)),
                 tx("num", X0 - 5, PY(g * v.om) + 3.5, (g < 0 ? "−" : "") + t.num(v.om, 1), "end"));
      });
      for (k = 0; k <= 6; k++) out.push(ln("tick", PX(k), YB, PX(k), YB + 3), tx("num", PX(k), YB + 14, String(k)));
      out.push(tx("lab", X1, YB + 30, '<tspan class="it">t</tspan> (s)', "end"));
      out.push(tx("lab", X0 + 4, YT - 6, '<tspan class="it">ω</tspan><tspan class="sub" dy="2">i</tspan>' +
        '<tspan dy="-2"> (rad/s)</tspan>', "start"));
      [[0, "line"], [2, "alt"], [1, "path"]].forEach(function (p) {
        var pts = r.tr.map(function (w, i) { return f(PX(i * H0 * EVERY)) + "," + f(PY(w[p[0]])); });
        out.push('<polyline class="' + p[1] + '" points="' + pts.join(" ") + '"/>');
      });
      [["ω₁", "line"], ["ω₂", "path"], ["ω₃", "alt"]].forEach(function (n, i) {
        var x = X1 - 108 + 38 * i;
        out.push(ln(n[1], x, YT - 9, x + 12, YT - 9), tx("lab", x + 15, YT - 5.5, '<tspan class="it">' + n[0] +
          "</tspan>", "start"));
      });
      out.push(ln("ref", PX(v.t), YT, PX(v.t), YB));
      [m.w1, m.w2, m.w3].forEach(function (y) {
        out.push('<circle class="dot-a" cx="' + f(PX(v.t)) + '" cy="' + f(PY(y)) + '" r="2.6"/>');
      });
      out.push(tx("num", X0, YB + 30, (vi ? "quay quanh trục " : "spin about axis ") + v.axis, "start"));
      return out.join("");
    },
  };
})());
