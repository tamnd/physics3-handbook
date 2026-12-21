/* E1, chapter 1, fig:chg-coulomb-vector. Charge 2 (q2 = +1) at r2 = (0.5, 1.7) and charge 1 at r1 = (x, y), with
   k = 1, as in the still program figs/E1/e1-01-coulomb-vector.py. The vector r12 = r1 - r2 runs from charge 2 to
   charge 1, drawn 0.45 beside the line of the charges, and r-hat-12 continues it at charge 1. F12 = q1 q2 r-hat-12 /
   r12^2 acts on charge 1 and F21 = -F12 on charge 2. The arrows have the length 0.9 of the still picture at its
   force, 1/9.36, and grow with F; when they would leave the frame or meet, both shrink together. At (3.5, 1.1) with
   q1 = +1 it is panel (a) of the still picture. */
phbFigure("coulomb-drag", (function () {
  var R2 = [0.5, 1.7], RC = 0.17, LF = 0.9, F0 = 1 / 9.36, OFF = 0.45;
  var W = 350, H = 226, S = 56, OX = 34, TOP = 3.3, XR = [-0.5, 5.6], YR = [-0.4, 3.35];

  function f(x) { return Number(x).toFixed(2); }
  function X(x) { return OX + S * x; }
  function Y(y) { return 12 + S * (TOP - y); }
  function tx(c, p, s, anchor, dx, dy) {
    return '<text class="' + c + '" x="' + f(X(p[0]) + (dx || 0)) + '" y="' + f(Y(p[1]) + (dy || 0)) +
      '" text-anchor="' + (anchor || "middle") + '">' + s + "</text>";
  }
  function arrow(c, p, q, hl) {
    var a = [X(p[0]), Y(p[1])], b = [X(q[0]), Y(q[1])], n = Math.hypot(b[0] - a[0], b[1] - a[1]);
    if (n < 1) return "";
    var ux = (b[0] - a[0]) / n, uy = (b[1] - a[1]) / n, h = Math.min(hl || 7, 0.5 * n), w = h * 0.45;
    var bx = b[0] - ux * h, by = b[1] - uy * h;
    return '<line class="' + c + '" x1="' + f(a[0]) + '" y1="' + f(a[1]) + '" x2="' + f(bx) + '" y2="' + f(by) +
      '"/><polygon class="' + (c === "alt" ? "fill-ink" : c) + ' head" points="' + f(b[0]) + "," + f(b[1]) + " " + f(bx - uy * w) + "," +
      f(by + ux * w) + " " + f(bx + uy * w) + "," + f(by - ux * w) + '"/>';
  }
  function vec(name, sub) {
    return '<tspan font-weight="bold">' + name + '</tspan><tspan class="sub" dy="3">' + sub + "</tspan>";
  }
  function room(p, d) {   // how far from p along d the frame reaches
    var t = 1e9;
    if (d[0] > 1e-9) t = Math.min(t, (XR[1] - p[0]) / d[0]);
    if (d[0] < -1e-9) t = Math.min(t, (XR[0] - p[0]) / d[0]);
    if (d[1] > 1e-9) t = Math.min(t, (YR[1] - p[1]) / d[1]);
    if (d[1] < -1e-9) t = Math.min(t, (YR[0] - p[1]) / d[1]);
    return t;
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var dx = v.x - R2[0], dy = v.y - R2[1], r2 = dx * dx + dy * dy;
      return { r: Math.sqrt(r2), F: Math.abs(v.q) / r2, say: v.q > 0 ? "like" : (v.q < 0 ? "unlike" : "none") };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      var R1 = [v.x, v.y], d = m.r, U = [(R1[0] - R2[0]) / d, (R1[1] - R2[1]) / d], N = [-U[1], U[0]];
      function at(p, s, n) { return [p[0] + s * U[0] + (n || 0) * N[0], p[1] + s * U[1] + (n || 0) * N[1]]; }
      // the origin and the position vectors
      out.push('<circle class="dot" cx="' + f(X(0)) + '" cy="' + f(Y(0)) + '" r="2.2"/>', tx("lab it", [0, 0], "O",
        "end", -4, 12));
      out.push(arrow("alt", [0, 0], at(R1, -RC), 6), arrow("alt", [0, 0], at(R2, -RC * 0.7, -RC * 0.7), 6));
      out.push(tx("num", [R1[0] * 0.55, R1[1] * 0.55], vec("r", "1"), "start", 5, 12));
      out.push(tx("num", [R2[0] * 0.5, R2[1] * 0.5], vec("r", "2"), "end", -6, 4));
      // r12 beside the line of the charges, and r-hat-12 at charge 1
      // r12 beside the line of the charges, on its left as in the still picture, and r-hat-12 at charge 1
      var sd = 1;
      var off = sd * OFF, a0 = at(R2, 0, off), a1 = at(R1, 0, off), tip = at(R1, 0.55, off);
      [[at(R2, 0, sd * RC), at(R2, 0, off + sd * 0.08)], [at(R1, 0, sd * RC), at(R1, 0, off + sd * 0.08)]].forEach(function (s) {
        out.push('<line class="ref" x1="' + f(X(s[0][0])) + '" y1="' + f(Y(s[0][1])) + '" x2="' + f(X(s[1][0])) +
          '" y2="' + f(Y(s[1][1])) + '"/>');
      });
      out.push(arrow("vel", a0, a1), arrow("vel", a1, tip));
      out.push(tx("lab", at(R2, d / 2, off + sd * 0.2), vec("r", "12"), "middle", 0, 4));
      var hat = at(R1, 0.7, off + sd * 0.12), ha = U[0] < -0.3 ? "end" : "start";
      out.push(tx("lab", hat,
        '<tspan font-weight="bold">r̂</tspan><tspan class="sub" dy="3">12</tspan>', ha, 0, 4));
      // the charges
      [[R1, v.q], [R2, 1]].forEach(function (c) {
        out.push('<circle class="' + (c[1] > 0 ? "soft" : "body") + '" cx="' + f(X(c[0][0])) + '" cy="' +
          f(Y(c[0][1])) + '" r="' + f(S * RC) + '"/>');
        if (c[1]) out.push(tx(c[1] > 0 ? "lab a" : "lab", c[0], c[1] > 0 ? "+" : "−", "middle", 0, 4));
      });
      out.push(tx("lab it", at(R1, 0, -RC), 'q<tspan class="sub" dy="3">1</tspan>', "middle", 0, 14));
      // the label of q2 goes behind charge 2, or ahead of it when F21 points back
      out.push(v.q > 0 ? tx("lab it", at(R2, 0.32, RC + 0.02), 'q<tspan class="sub" dy="3">2</tspan>', "start", 0, 2) :
        tx("lab it", at(R2, -RC * 0.7, RC * 0.7), 'q<tspan class="sub" dy="3">2</tspan>', "end", -2, -2));
      // the two forces, of equal length
      if (v.q !== 0) {
        var s = v.q > 0 ? 1 : -1, L = LF * m.F / F0;
        var d1 = [s * U[0], s * U[1]], d2 = [-s * U[0], -s * U[1]];
        L = Math.min(L, room(at(R1, s * RC), d1) - 0.05, room(at(R2, -s * RC), d2) - 0.05);
        if (s < 0) L = Math.min(L, d / 2 - RC - 0.08);
        var p1 = at(R1, s * RC), q1 = at(R1, s * (RC + L)), p2 = at(R2, -s * RC), q2 = at(R2, -s * (RC + L));
        out.push(arrow("force", p1, q1), arrow("force", p2, q2));
        var m1 = at(R1, s * (RC + L / 2), -0.22), m2 = at(R2, -s * (RC + L / 2), -0.22);
        out.push(tx("lab a", m1, vec("F", "12"), "middle", 0, 4), tx("lab a", m2, vec("F", "21"), "middle", 0, 4));
      }
      return out.join("");
    },
  };
})());
