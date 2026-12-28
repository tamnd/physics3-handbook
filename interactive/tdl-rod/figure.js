/* R1, chapter 3, fig:tdl-rod. A rod of length L0 at rest on the platform and a clock that passes it at beta c, as
   figs/R1/r1-03-rod.py and der:tdl-contraction. Each panel has two rows: the clock at the rear end of the rod (start)
   and at its front end (end). (a) The frame of the platform: the rod is L0 long, the trip takes L0/v and the clock
   advances L0/(gamma v). (b) The frame of the clock: the rod moves to the left and is L0/gamma long; its two ends
   pass the clock L0/(gamma v) apart. Both panels use 200 px for L0. Times are in units of L0/c. The reader sets
   beta; the start value 0.6 is the still picture. */
phbFigure("tdl-rod", (function () {
  var W = 480, H = 300, L = 200, X0 = 240, YA = [48, 98], YB = [190, 240];
  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function sub(s) { return '<tspan class="sub" dx="1.5" dy="3">' + s + '</tspan><tspan dy="-3">\u200b</tspan>'; }
  function rect(c, x, y, w, h) {
    return '<rect class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" width="' + f(w) + '" height="' + f(h) + '"/>';
  }
  function circ(c, x, y, r) {
    return '<circle class="' + c + '" cx="' + f(x) + '" cy="' + f(y) + '" r="' + f(r) + '"/>';
  }
  // an arrow from (x1, y1) to (x2, y2) with a head of 7 px, in the class c
  function arrow(c, x1, y1, x2, y2) {
    var d = Math.hypot(x2 - x1, y2 - y1);
    if (d < 1) { return ""; }
    var ux = (x2 - x1) / d, uy = (y2 - y1) / d, bx = x2 - 7 * ux, by = y2 - 7 * uy;
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(bx) + '" y2="' + f(by) + '"/>' +
      '<polygon class="' + c + ' head" points="' + f(x2) + "," + f(y2) + " " + f(bx - 3.5 * uy) + "," +
      f(by + 3.5 * ux) + " " + f(bx + 3.5 * uy) + "," + f(by - 3.5 * ux) + '"/>';
  }
  function rod(x0, x1, y) { return rect("body", x0, y - 4, x1 - x0, 8); }
  // the clock above the rod at x, with its reading
  function clock(x, y, s) { return circ("dot-a", x, y - 14, 4) + tx("lab a", x, y - 24, s); }
  function dim(x0, x1, y, s) {
    return ln("muted", x0, y, x1, y) + ln("muted", x0, y - 4, x0, y + 4) + ln("muted", x1, y - 4, x1, y + 4) +
      tx("lab", (x0 + x1) / 2, y + 15, s);
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var b = v.beta, g = 1 / Math.sqrt(1 - b * b);
      return { gamma: g, len: 1 / g, trip: 1 / b, clock: 1 / (g * b), say: "rod" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", n = t.num, out = [];
      var l0 = it("L") + sub("0"), unit = " " + l0 + "/" + it("c"), l1 = L * m.len;
      var rows = vi ? ["lúc đầu", "lúc cuối"] : ["start", "end"];
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      // (a) the frame of the platform
      out.push(tx("lab", W / 2, 14, vi ? "hệ quy chiếu của sân ga" : "frame of the platform"));
      YA.forEach(function (y, k) { out.push(tx("lab", 6, y + 4, rows[k], "start"), rod(X0, X0 + L, y)); });
      out.push(clock(X0, YA[0], n(0, 0)));
      out.push(arrow("vel", X0 + 10, YA[0] - 14, X0 + 50, YA[0] - 14));
      out.push(tx("lab", X0 + 56, YA[0] - 10, it("v") + " = " + n(v.beta, 2) + it("c"), "start"));
      out.push(clock(X0 + L, YA[1], n(m.clock, 2) + unit));
      out.push(dim(X0, X0 + L, YA[1] + 20, l0));
      // (b) the frame of the clock
      out.push(tx("lab", W / 2, 156, vi ? "hệ quy chiếu của đồng hồ" : "frame of the clock"));
      YB.forEach(function (y, k) { out.push(tx("lab", 6, y + 4, rows[k], "start")); });
      out.push(rod(X0, X0 + l1, YB[0]), clock(X0, YB[0], n(0, 0)));
      out.push(arrow("vel", X0 + l1, YB[0] + 20, X0 + l1 - 40, YB[0] + 20));
      out.push(tx("lab", X0 + l1 + 5, YB[0] + 24, it("v"), "start"));
      out.push(rod(X0 - l1, X0, YB[1]), clock(X0, YB[1], n(m.clock, 2) + unit));
      out.push(dim(X0 - l1, X0, YB[1] + 20, n(m.len, 2) + l0));
      return out.join("");
    },
  };
})());
