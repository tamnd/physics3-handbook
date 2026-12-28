/* R1, chapter 8, fig:emc-collision. The glancing collision of two equal balls of figs/R1/r1-08-collision.py, seen
   from a frame F that moves at the speed f along x. In Alice's frame S (f = 0) ball A moves along y at u and comes
   back; ball B, thrown along -y' at u in Bob's frame S', which moves at v = 0.6c, has (v, -u/gamma_v) and leaves
   with (v, +u/gamma_v) (eq:emc-ball-b). The velocity addition of eq:lrt-add gives the velocities in F:
   A (-f, +-u/gamma_f) and B ((v - f)/(1 - v f), -+(u/gamma_v)/(gamma_f (1 - v f))). The arrows are drawn from one
   point in units of c, solid before and dashed after, inside the dotted circle of the speed of light. Newton's sum
   m(u_yA + u_yB) changes in the collision except at f = c/3, the middle frame; the sum of gamma m u_y is zero in
   every frame. The start value is Alice's frame with u = 0.5c, the figure. */
phbFigure("emc-collision", (function () {
  var W = 460, H = 250, V = 0.6;
  var X0 = 135, Y0 = 122, K = 98;                            // the origin in px, and px per unit of c
  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2, extra) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"' +
      (extra || "") + "/>";
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function sub(s) { return '<tspan class="sub" dy="3">' + s + '</tspan><tspan dy="-3">\u200b</tspan>'; }
  // an arrow from (x1, y1) to (x2, y2) in px with a head of 7 px; the line in the class c, the head in h
  function arrow(c, h, x1, y1, x2, y2, extra) {
    var d = Math.hypot(x2 - x1, y2 - y1), ux = (x2 - x1) / d, uy = (y2 - y1) / d, bx = x2 - 7 * ux, by = y2 - 7 * uy;
    return ln(c, x1, y1, bx, by, extra) + '<polygon class="' + h + ' head" points="' + f(x2) + "," + f(y2) + " " +
      f(bx - 3.5 * uy) + "," + f(by + 3.5 * ux) + " " + f(bx + 3.5 * uy) + "," + f(by - 3.5 * ux) + '"/>';
  }
  function px(x) { return X0 + K * x; }
  function py(y) { return Y0 - K * y; }
  function clean(x) { return Math.abs(x) < 1e-12 ? 0 : x; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var fr = v.f, u = v.u, gf = 1 / Math.sqrt(1 - fr * fr), gv = 1 / Math.sqrt(1 - V * V);
      var ax = -fr, ay = u / gf;                                   // A before; after, ay changes sign
      var bx = (V - fr) / (1 - V * fr), by = -(u / gv) / (gf * (1 - V * fr));   // B before; after, by changes sign
      var ga = 1 / Math.sqrt(1 - ax * ax - ay * ay), gb = 1 / Math.sqrt(1 - bx * bx - by * by);
      var newton = clean(ay + by), rel = clean(ga * ay + gb * by);
      var say = fr === 0 ? "alice" : (Math.abs(fr - V) < 1e-9 ? "bob" : (Math.abs(fr - 1 / 3) < 0.006 ? "middle" : "between"));
      return { ax: ax, ay: ay, bx: bx, by: by, newton: newton, change: clean(-2 * newton), rel: rel, say: say };
    },
    draw: function (v, m, t) {
      var out = [], k, vi = t.lang === "vi";
      var n = function (x, d) {                            // a true minus, and no minus on a zero
        var s = t.num(Math.abs(x), d);
        return x < 0 && /[1-9]/.test(s) ? "\u2212" + s : s;
      };
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      // the dotted circle of the speed of light, and the axes at the left and the bottom of the diagram
      out.push('<circle class="muted" cx="' + f(px(0)) + '" cy="' + f(py(0)) + '" r="' + f(K) + '" stroke-dasharray="1.5 2.5"/>');
      var xl = px(-1.06), yb = py(-1.06);
      out.push(arrow("axis", "fill-ink", xl, yb, px(1.12), yb), arrow("axis", "fill-ink", xl, yb, xl, py(1.12)));
      for (k = -1; k <= 1; k++) {
        out.push(ln("tick", px(k), yb, px(k), yb + 4), tx("num", px(k), yb + 15, n(k, 0)));
        out.push(ln("tick", xl - 4, py(k), xl, py(k)), tx("num", xl - 7, py(k) + 3.5, n(k, 0), "end"));
      }
      out.push(tx("lab", px(1.12) - 2, yb - 9, it("u") + sub("x") + "/" + it("c"), "end"));
      out.push(tx("lab", xl + 6, py(1.12) + 9, it("u") + sub("y") + "/" + it("c"), "start"));
      // the arrows: A in the accent, B in ink; solid before, dashed after
      var dash = ' stroke-dasharray="4 3"';
      out.push(arrow("path", "fill-a", px(0), py(0), px(m.ax), py(m.ay)));
      out.push(arrow("path", "fill-a", px(0), py(0), px(m.ax), py(-m.ay), dash));
      out.push(arrow("line", "fill-ink", px(0), py(0), px(m.bx), py(m.by)));
      out.push(arrow("line", "fill-ink", px(0), py(0), px(m.bx), py(-m.by), dash));
      out.push('<circle class="dot" cx="' + f(px(0)) + '" cy="' + f(py(0)) + '" r="2.2"/>');
      // the names at the tips: A to the left, B to the right
      [m.ay, -m.ay].forEach(function (y) {
        out.push(tx("lab a", px(m.ax) - 7, py(y) + 4 + (y > 0 ? -2 : 6), it("A"), "end"));
      });
      [m.by, -m.by].forEach(function (y) {
        out.push(tx("lab", px(m.bx) + 7, py(y) + 4 + (y > 0 ? -2 : 6), it("B"), "start"));
      });
      // the numbers at the right
      var xr = 268, y = 34;
      var rows = [
        ["lab", (vi ? "hệ quy chiếu có tốc độ " : "frame moving at ") + n(v.f, 2) + it("c")],
        ["lab", it("u") + " = " + n(v.u, 1) + it("c") + ",  " + it("v") + " = " + n(V, 1) + it("c")],
        null,
        ["lab", (vi ? "Newton, " : "Newton, ") + "Σ" + it("u") + sub("y") + "/" + it("c") + " = " + n(m.newton, 3)],
        ["lab", (vi ? "thay đổi: " : "change: ") + n(m.change, 3)],
        null,
        ["lab a", "Σ" + it("γu") + sub("y") + "/" + it("c") + " = " + n(m.rel, 3)],
        ["lab a", (vi ? "thay đổi: " : "change: ") + n(0, 3)],
        null,
        ["num", vi ? "liền: trước va chạm" : "solid: before"],
        ["num", vi ? "nét đứt: sau va chạm" : "dashed: after"],
      ];
      rows.forEach(function (r) {
        y += r ? 18 : 8;
        if (r) { out.push(tx(r[0], xr, y, r[1], "start")); }
      });
      return out.join("");
    },
  };
})());
