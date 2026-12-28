/* F4, chapter 12, fig:tns-axes. The wind of 10.0 m/s from the north, v = (0, -10.0) in east and north, and the axes
   turned by phi from east: x'1 at phi, x'2 at phi + 90 degrees, with a grey strip of runway along x'1. The components
   v'_1 = -10 sin phi and v'_2 = -10 cos phi (eq:tns-vector-rule with eq:tns-turn-plane) are thin arrows along the new
   axes with dashed projections from the tip of the wind; the old axes are dashed. Right, the table rho v'_i v'_j in
   pascals with rho = 1.20 kg/m^3, and its trace, which stays 120 Pa. The wind is drawn to 9 px per m/s. At the start,
   phi = 60 degrees, it is panel (b) of figs/F4/f4-12-axes.py: v' = (-8.66, -5.00). */
phbFigure("tns-turn", (function () {
  var W = 372, H = 250, OX = 125, OY = 118, K = 9, RA = 100, RHO = 1.2, V = 10;
  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function arrow(c, head, x1, y1, x2, y2) {
    var n = Math.sqrt((x2 - x1) * (x2 - x1) + (y2 - y1) * (y2 - y1));
    if (n < 0.5) return "";
    var ux = (x2 - x1) / n, uy = (y2 - y1) / n, h = Math.min(6, n), w = 3.2, bx = x2 - ux * h, by = y2 - uy * h;
    return ln(c, x1, y1, bx, by) + '<polygon class="' + head + '" points="' + f(x2) + "," + f(y2) + " " +
      f(bx - uy * w) + "," + f(by + ux * w) + " " + f(bx + uy * w) + "," + f(by - ux * w) + '"/>';
  }
  function c0(x) { return Math.abs(x) < 1e-9 ? 0 : x; }
  function comps(phi) {
    var a = phi * Math.PI / 180;
    return [c0(-V * Math.sin(a)), c0(-V * Math.cos(a))];
  }
  function name(k) {
    return '<tspan class="it">x</tspan>′<tspan class="sub" dy="3">' + k + "</tspan>";
  }
  function vname(k) {
    return '<tspan class="it">v</tspan>′<tspan class="sub" dy="3">' + k + "</tspan>";
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var phi = Math.round(Number(v.phi)), c = comps(phi), say = "turned";
      if (phi === 0 || phi === 180) say = "across";
      if (phi === 90) say = "along";
      return { v1: c[0], v2: c[1], speed: Math.sqrt(c[0] * c[0] + c[1] * c[1]), p12: c0(RHO * c[0] * c[1]),
        tr: RHO * (c[0] * c[0] + c[1] * c[1]), say: say };
    },
    draw: function (v, m, tr) {
      var vi = tr.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      var a = Number(v.phi) * Math.PI / 180, e1 = [Math.cos(a), -Math.sin(a)], e2 = [-Math.sin(a), -Math.cos(a)];
      var c = [m.v1, m.v2], w = 11, tipx = OX, tipy = OY + K * V, k;
      // the runway along x'1
      out.push('<polygon class="fill-grid" points="' + [[RA, w], [RA, -w], [-RA, -w], [-RA, w]].map(function (p) {
        return f(OX + p[0] * e1[0] + p[1] * e2[0]) + "," + f(OY + p[0] * e1[1] + p[1] * e2[1]);
      }).join(" ") + '"/>');
      // the old axes, east and north
      out.push(ln("ref", OX - RA, OY, OX + RA, OY), ln("ref", OX, OY - RA, OX, OY + RA));
      // each name goes on the side of its old axis away from a new axis that runs close to it
      var up = 1, below = 1;
      [e1, e2].forEach(function (e) {
        var u = e[1] < 0 ? e : [-e[0], -e[1]], r = e[0] > 0 ? e : [-e[0], -e[1]];
        if (u[0] > 0 && u[0] < 0.5) up = -1;
        if (r[1] > 0 && r[1] < 0.5) below = -1;
      });
      out.push(tx("num", OX + RA - 2, below > 0 ? OY + 26 : OY - 18, vi ? "đông" : "east", "end"));
      out.push(tx("num", OX + 6 * up, OY - RA + 30, vi ? "bắc" : "north", up > 0 ? "start" : "end"));
      // the new axes
      [e1, e2].forEach(function (e, j) {
        out.push(arrow("axis", "fill-ink head", OX - RA * e[0], OY - RA * e[1], OX + RA * e[0], OY + RA * e[1]));
        out.push(tx("lab", OX + (RA + 11) * e[0], OY + (RA + 11) * e[1] + 4, name(j + 1)));
      });
      // the components and their projections
      for (k = 0; k < 2; k++) {
        var e = k === 0 ? e1 : e2, px = OX + K * c[k] * e[0], py = OY + K * c[k] * e[1];
        if (Math.abs(c[k]) * K < 4) continue;
        out.push(ln("ref", tipx, tipy, px, py));
        out.push(arrow("line", "fill-ink head", OX, OY, px, py));
        // the label on the side of the arrow away from the wind
        var o = k === 0 ? e2 : e1, side = c[1 - k] > 0 ? -13 : 13;
        if (Math.abs(c[k]) * K >= 20) {
          out.push(tx("lab", OX + K * c[k] * e[0] / 2 + side * o[0], OY + K * c[k] * e[1] / 2 + side * o[1] + 4,
            vname(k + 1)));
        }
      }
      // the wind
      out.push(arrow("force", "fill-a head", OX, OY, tipx, tipy));
      // its name on the side away from the lower half of a new axis that runs close to it
      var lo = 1;
      [e1, e2].forEach(function (e) {
        var d = e[1] > 0 ? e : [-e[0], -e[1]];
        if (d[0] > 0 && d[0] < 0.5) lo = -1;
      });
      out.push(tx("lab vel", tipx + 9 * lo, tipy - 2, "v", lo > 0 ? "start" : "end"));
      // the table rho v'_i v'_j in pascals and its trace
      var X0 = 274, X1 = 332, Y0 = 70, p = [RHO * c[0] * c[0], m.p12, m.p12, RHO * c[1] * c[1]];
      out.push(tx("lab", (X0 + X1) / 2, Y0 - 30, "ρ" + vname("i") + '<tspan dy="-3">\u200b</tspan>' + vname("j") + '<tspan dy="-3">\u00a0(Pa)</tspan>'));
      out.push('<polyline class="line" points="' + f(X0 - 22) + "," + f(Y0 - 14) + " " + f(X0 - 26) + "," +
        f(Y0 - 14) + " " + f(X0 - 26) + "," + f(Y0 + 30) + " " + f(X0 - 22) + "," + f(Y0 + 30) + '"/>');
      out.push('<polyline class="line" points="' + f(X1 + 22) + "," + f(Y0 - 14) + " " + f(X1 + 26) + "," +
        f(Y0 - 14) + " " + f(X1 + 26) + "," + f(Y0 + 30) + " " + f(X1 + 22) + "," + f(Y0 + 30) + '"/>');
      out.push(tx("num", X0, Y0, tr.num(c0(p[0]), 1)), tx("num", X1, Y0, tr.num(p[1], 1).replace("-", "\u2212")));
      out.push(tx("num", X0, Y0 + 22, tr.num(p[2], 1).replace("-", "\u2212")), tx("num", X1, Y0 + 22, tr.num(c0(p[3]), 1)));
      out.push(tx("lab", (X0 + X1) / 2, Y0 + 56, (vi ? "vết " : "trace ") + tr.num(m.tr, 1)));
      out.push(tx("lab", (X0 + X1) / 2, Y0 + 80, (vi ? "độ dài " : "length ") + tr.num(m.speed, 2) + " m/s"));
      return out.join("");
    },
  };
})());
