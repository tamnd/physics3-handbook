/* T1, chapter 10, fig:fre-square. The square of the potentials with the paths of the chosen potential drawn strong: from
   each of its two variables across the diagonal, plus along the arrow and minus against it. On the right the change is
   written out and worked for one mole of nitrogen at 300 K and 100 kPa, when S or T changes by a percent and V or p by
   b percent. The layout is that of the still picture, figs/T1/t1-10-square.py. */
phbFigure("fre-square", (function () {
  var R = 8.314462618, T0 = 300, P0 = 1e5, V0 = R * T0 / P0, S0 = 191.609 + 3.5 * R * Math.log(300 / 298.15);
  var W = 380, H = 208, X = 40, Y = 38, A = 124;
  var AT = { V: [0, 0], T: [1, 0], S: [0, 1], p: [1, 1] }, MID = { F: [0.5, 0], G: [1, 0.5], H: [0.5, 1], U: [0, 0.5] };
  var NAMES = ["U", "H", "F", "G"], VARS = { U: ["S", "V"], H: ["S", "p"], F: ["T", "V"], G: ["T", "p"] };
  var OVER = { S: "T", T: "S", p: "V", V: "p" }, ALONG = { S: 1, p: 1, T: -1, V: -1 };
  var VALUE = { S: S0, T: T0, V: V0, p: P0 };

  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function pos(k) { return [X + A * AT[k][0], Y + A * AT[k][1]]; }
  function step(k, percent) { return ALONG[k] * VALUE[OVER[k]] * VALUE[k] * percent / 100; }
  function name(v) { return NAMES[Math.round(v.e) - 1]; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var e = name(v), one = step(VARS[e][0], v.a), two = step(VARS[e][1], v.b);
      return { one: one, two: two, sum: one + two, say: e.toLowerCase() };
    },
    draw: function (v, m, t) {
      var e = name(v), on = VARS[e], out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      out.push('<rect class="body" x="' + X + '" y="' + Y + '" width="' + A + '" height="' + A + '"/>');
      ["S", "p"].forEach(function (k) {
        // the arrow of the figure always points from k to the corner across
        var a = pos(k), b = pos(OVER[k]), dx = (b[0] - a[0]) / A, dy = (b[1] - a[1]) / A, d = 17;
        var used = on.indexOf(k) >= 0 || on.indexOf(OVER[k]) >= 0 ? "path" : "muted";
        var x = b[0] - d * dx, y = b[1] - d * dy;
        out.push(ln(used, a[0] + d * dx, a[1] + d * dy, x, y), ln(used, x, y, x - 9 * dx, y - 1 * dy),
          ln(used, x, y, x - 1 * dx, y - 9 * dy));
      });
      Object.keys(AT).forEach(function (k) {
        var a = pos(k), hot = on.indexOf(k) >= 0;
        out.push('<circle class="' + (hot ? "soft" : "body") + '" cx="' + f(a[0]) + '" cy="' + f(a[1]) + '" r="13"/>');
        out.push(tx("lab", a[0], a[1] + 4, it(k)));
      });
      Object.keys(MID).forEach(function (k) {
        var q = MID[k], ox = q[0] === 0 ? -18 : q[0] === 1 ? 18 : 0, oy = q[1] === 0 ? -14 : q[1] === 1 ? 18 : 0;
        var x = X + A * q[0] + ox, y = Y + A * q[1] + oy;
        if (k === e) out.push('<circle class="soft" cx="' + f(x) + '" cy="' + f(y) + '" r="12"/>');
        out.push(tx(k === e ? "lab a" : "lab", x, y + 4, it(k)));
      });
      // the change, written out
      function sign(k) { return ALONG[k] > 0 ? "+" : "−"; }
      function change(k, percent) {
        var unit = { S: " J/K", T: " K", V: " L", p: " kPa" }[k], scale = { S: 1, T: 1, V: 1000, p: 0.001 }[k];
        var x = VALUE[k] * percent / 100 * scale;
        return "d" + it(k) + " = " + t.num(Math.abs(x) < 5e-4 ? 0 : x, 2) + unit;
      }
      function term(k) { return (sign(k) === "+" ? "+ " : "−") + it(OVER[k]) + " d" + it(k); }
      function joule(x) { return t.num(Math.abs(x) < 0.05 ? 0 : x, 1) + " J"; }
      var rx = 222;
      out.push(tx("lab a", rx, 42, "d" + it(e) + " = " + term(on[0]).replace("+ ", "") + " " + term(on[1]).replace("−", "− "), "start"));
      out.push(tx("lab", rx, 74, change(on[0], v.a), "start"), tx("lab", rx, 92, change(on[1], v.b), "start"));
      out.push(tx("lab", rx, 122, term(on[0]) + " = " + joule(m.one), "start"));
      out.push(tx("lab", rx, 140, term(on[1]) + " = " + joule(m.two), "start"));
      out.push(tx("lab a", rx, 164, "d" + it(e) + " = " + joule(m.sum), "start"));
      return out.join("");
    },
  };
})());
