/* E1, chapter 1, fig:chg-induction. A metal sphere of radius 0.75 on an insulating stand, a negative rod with six
   minus signs, and a wire from the far side of the sphere to the ground through a switch, as in the still program
   figs/E1/e1-01-induction.py. Four free electrons go to the far side and leave four plus signs on the near side.
   The steps: 1 rod near, 2 wire closed (the electrons leave), 3 wire opened, 4 rod taken away (the plus signs
   spread). With wrong = 1, step 3 takes the rod away first: the electrons come back, and the sphere ends neutral.
   At step 1 it is panel (a) of the still picture. */
phbFigure("induction-can", (function () {
  var R = 0.75, N = 4, NROD = 6, YG = -1.45;
  var W = 300, H = 206, S = 60, OX = 170, OY = 64;
  var CAP = {
    en: ["(a) rod near", "(b) grounded", "(c) ground removed", "(d) rod taken away", "(c) rod taken away first",
      "(d) ground removed, too late"],
    vi: ["(a) thanh ở gần", "(b) nối đất", "(c) ngắt nối đất", "(d) đưa thanh ra xa", "(c) đưa thanh ra xa trước",
      "(d) ngắt nối đất, quá muộn"],
  };

  function f(x) { return Number(x).toFixed(2); }
  function X(x) { return OX + S * x; }
  function Y(y) { return OY - S * y; }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(X(x1)) + '" y1="' + f(Y(y1)) + '" x2="' + f(X(x2)) + '" y2="' +
      f(Y(y2)) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(X(x)) + '" y="' + f(Y(y)) + '" text-anchor="' + (anchor || "middle") +
      '">' + s + "</text>";
  }
  function sign(p, s) { return tx(s > 0 ? "lab a" : "lab", p[0], p[1] - 0.07, s > 0 ? "+" : "−"); }
  function arc(n, r, a0, a1) {
    var out = [], k;
    for (k = 0; k < n; k++) {
      var a = (a0 + (a1 - a0) * (k + 0.5) / n) * Math.PI / 180;
      out.push([r * Math.cos(a), r * Math.sin(a)]);
    }
    return out;
  }
  var NEAR = arc(N, 0.74 * R, 125, 235), FAR = arc(N, 0.74 * R, -55, 55), ALL = arc(N, 0.74 * R, 45, 405);
  function arrow(c, x1, y1, x2, y2) {   // in drawing units
    var a = [X(x1), Y(y1)], b = [X(x2), Y(y2)], n = Math.hypot(b[0] - a[0], b[1] - a[1]);
    var ux = (b[0] - a[0]) / n, uy = (b[1] - a[1]) / n, h = 6, w = 3, bx = b[0] - ux * h, by = b[1] - uy * h;
    return '<line class="' + c + '" x1="' + f(a[0]) + '" y1="' + f(a[1]) + '" x2="' + f(bx) + '" y2="' + f(by) +
      '"/><polygon class="' + c + ' head" points="' + f(b[0]) + "," + f(b[1]) + " " + f(bx - uy * w) + "," +
      f(by + ux * w) + " " + f(bx + uy * w) + "," + f(by - ux * w) + '"/>';
  }
  // the state of each step: rod present, wire closed (null: no wire), plus and minus signs, electron flow
  function state(v) {
    var s = Math.round(v.step), w = v.wrong > 0.5 && s >= 3;
    if (s === 1) return { cap: 0, rod: true, wire: null, plus: NEAR, minus: FAR, flow: 0, Q: 0, say: "near" };
    if (s === 2) return { cap: 1, rod: true, wire: true, plus: NEAR, minus: [], flow: -1, Q: 4, say: "ground" };
    if (s === 3 && !w) return { cap: 2, rod: true, wire: false, plus: NEAR, minus: [], flow: 0, Q: 4, say: "open" };
    if (s === 3) return { cap: 4, rod: false, wire: true, plus: [], minus: [], flow: 1, Q: 0, say: "back" };
    if (!w) return { cap: 3, rod: false, wire: null, plus: ALL, minus: [], flow: 0, Q: 4, say: "away" };
    return { cap: 5, rod: false, wire: false, plus: [], minus: [], flow: 0, Q: 0, say: "neutral" };
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var st = state(v);
      return { Q: st.Q, say: st.say };
    },
    draw: function (v, m, t) {
      var st = state(v), out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], k;
      // the stand and the sphere
      out.push(ln("line", 0, -R, 0, -R - 0.85), ln("line", -0.35, -R - 0.85, 0.35, -R - 0.85));
      out.push('<circle class="body" cx="' + f(X(0)) + '" cy="' + f(Y(0)) + '" r="' + f(S * R) + '"/>');
      // the rod
      if (st.rod) {
        out.push('<rect class="fill-soft" x="' + f(X(-2.7)) + '" y="' + f(Y(0.2)) + '" width="' + f(S * 1.65) +
          '" height="' + f(S * 0.4) + '" rx="' + f(S * 0.2) + '"/>');
        out.push('<rect class="muted" x="' + f(X(-2.7)) + '" y="' + f(Y(0.2)) + '" width="' + f(S * 1.65) +
          '" height="' + f(S * 0.4) + '" rx="' + f(S * 0.2) + '"/>');
        for (k = 0; k < NROD; k++) out.push(sign([-2.7 + (k + 0.5) / NROD * 1.65, 0], -1));
      }
      st.plus.forEach(function (p) { out.push(sign(p, 1)); });
      st.minus.forEach(function (p) { out.push(sign(p, -1)); });
      // the wire to the ground, through the switch
      if (st.wire !== null) {
        out.push(ln("line", R, 0, 1.0, 0));
        out.push('<circle class="dot" cx="' + f(X(1.0)) + '" cy="' + f(Y(0)) + '" r="2.2"/>');
        out.push('<circle class="dot" cx="' + f(X(1.35)) + '" cy="' + f(Y(0)) + '" r="2.2"/>');
        out.push(st.wire ? ln("line", 1.0, 0, 1.35, 0) : ln("line", 1.0, 0, 1.29, 0.24));
        out.push(ln("line", 1.35, 0, 1.35, YG));
        [1.0, 0.65, 0.3].forEach(function (g, i) { out.push(ln("line", 1.35 - 0.2 * g, YG - 0.12 * i, 1.35 + 0.2 * g, YG - 0.12 * i)); });
      }
      if (st.flow) {
        out.push(st.flow < 0 ? arrow("vel", 1.6, -0.35, 1.6, -1.25) : arrow("vel", 1.6, -1.25, 1.6, -0.35));
        out.push(tx("lab", 1.7, -0.86, "e<tspan class=\"sup\" dy=\"-4\">−</tspan>", "start"));
      }
      out.push('<text class="lab" x="' + f(W / 2) + '" y="' + f(H - 8) + '" text-anchor="middle">' +
        (CAP[t.lang] || CAP.en)[st.cap] + "</text>");
      return out.join("");
    },
  };
})());
