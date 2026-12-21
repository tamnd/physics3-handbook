/* M1, chapter 7, fig:collision-e-family. Cart A, 1.0 kg at 2.0 m/s, hits cart B of mass m_B at rest, with the
   coefficient of restitution e. eq:collision-e (collide() of figs/M1/_m1_07.py) gives v_Af = (p - e m_B u)/M and
   v_Bf = (p + e m_A u)/M, with p = m_A u and M = m_A + m_B; the centre of mass moves at p/M. The plot gives the three
   velocities against e from 0 to 1, as figs/M1/m1-07-collision-e-family.py does for m_B = 1.0 kg, with the points of
   the e that the reader sets. Under the axis, the words of the still picture: clay, rubber, springs. */
phbFigure("collision-e-family", (function () {
  var MA = 1.0, U = 2.0;
  var W = 360, H = 206, L = 46, R = 290, T = 12, B = 168, VLO = -1.2, VHI = 2.8;
  function X(e) { return L + (R - L) * e; }
  function Y(v) { return B - (B - T) * (v - VLO) / (VHI - VLO); }
  function vel(e, mb) {
    var M = MA + mb, p = MA * U;
    return { a: (p - e * mb * U) / M, b: (p + e * MA * U) / M, cm: p / M };
  }

  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function circ(c, x, y, r) { return '<circle class="' + c + '" cx="' + f(x) + '" cy="' + f(y) + '" r="' + r + '"/>'; }
  function sym(s, i) { return '<tspan class="it">' + s + '</tspan><tspan class="sub" dy="3">' + i + "</tspan>"; }
  function minus(s) { return s.replace("-", "\u2212"); }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var r = vel(v.e, v.mb), k = 0.5 * MA * r.a * r.a + 0.5 * v.mb * r.b * r.b;
      var say = v.e === 0 ? "stick" : Math.abs(r.a) < 5e-4 ? "stop" : r.a > 0 ? "on" : "back";
      return { va: r.a, vb: r.b, vcm: r.cm, vam: Math.abs(r.a), rel: r.b - r.a, p: MA * r.a + v.mb * r.b, k: k,
        say: say };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], k, vi = t.lang === "vi";
      // the grid and the axes: v from -1 to 2.5, e from 0 to 1
      for (k = -1; k <= 2.5; k += 0.5) {
        out.push(ln(k === 0 ? "axis" : "grid", L, Y(k), R, Y(k)));
        out.push(tx("num", L - 5, Y(k) + 3.5, minus(t.num(k, 1)), "end"));
      }
      out.push(ln("axis", L, B, R, B), ln("axis", L, B, L, Y(2.65)));
      for (k = 0; k <= 4; k++) out.push(ln("tick", X(k / 4), B, X(k / 4), B + 3), tx("num", X(k / 4), B + 13, t.num(k / 4, 2)));
      out.push(tx("lab", R + 16, B + 13, '<tspan class="it">e</tspan>', "start"));
      out.push(tx("lab", L - 30, T, sym("v", "f") + " (m/s)", "start"));
      var words = vi ? ["đất sét", "cao su", "lò xo"] : ["clay", "rubber", "springs"];
      for (k = 0; k < 3; k++) out.push(tx("num", X(k / 2), B + 28, words[k], k === 0 ? "start" : k === 2 ? "end" : "middle"));
      // the lines of the two carts and of the centre of mass, against e
      var a0 = vel(0, v.mb), a1 = vel(1, v.mb);
      out.push(ln("ref", L, Y(a0.cm), R, Y(a0.cm)));
      out.push(ln("line", X(0), Y(a0.a), X(1), Y(a1.a)), ln("path", X(0), Y(a0.b), X(1), Y(a1.b)));
      out.push(tx("lab a", R + 8, Y(a1.b) + 4, sym("v", "Bf"), "start"));
      out.push(tx("lab", R + 8, Y(a1.a) + 4, sym("v", "Af"), "start"));
      out.push(tx("num", R + 8, Y(a0.cm) + 4, '<tspan class="it">v</tspan><tspan class="sub" dy="3">cm</tspan>', "start"));
      // the collision that the reader sets
      var xe = X(v.e);
      out.push(ln("muted", xe, B, xe, T + 4));
      out.push(circ("body", xe, Y(m.vcm), 2.6), circ("dot", xe, Y(m.va), 3.2), circ("dot-a", xe, Y(m.vb), 3.6));
      return out.join("");
    },
  };
})());
