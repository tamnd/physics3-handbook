/* S14, chapter 3, fig:acc-signs (sec:acc-changing-velocity). Four panels, as the still figs/S14/s14-03-signs.py: in
   each a car on a road, with the axis x to the right. The open arrow is the velocity v and the thin solid arrow is
   the acceleration a. Top left v > 0, a > 0; top right v > 0, a < 0; bottom left v < 0, a < 0; bottom right v < 0,
   a > 0. The reader sets the starting speed v0, the size of a and the time t. The cars move to scale on a road of
   34 m; the car itself is drawn larger than to scale. The length of the open arrow is 5 px per m/s. The thin arrow
   has one length, because a does not change in time. A dot on the road marks the car at each whole second. A car on
   the right stops at ts = v0/a and then stays at rest, held by its brakes, so its a is zero from then on. The words
   above each car follow the signs at the time t. */
phbFigure("acc-signs", (function () {
  var W = 600, H = 304, TOL = 1e-9, ROAD = 34, START = 3, RX = 40, RW = 220, KV = 5, LA = 28;
  var PANELS = [[0, 4, 1, 1], [300, 4, 1, -1], [0, 146, -1, -1], [300, 146, -1, 1]];   // ox, oy, sign of v0, sign of a
  var WORDS = {
    up: ["speeds up", "nhanh lên"],
    down: ["slows down", "chậm lại"],
    rest: ["at rest", "đứng yên"],
    and: ["and", "và"],
    dots: ["Dots: the car at t = 0, 1, 2, 3 s. The cars move to scale.",
      "Các chấm: vị trí xe tại t = 0, 1, 2, 3 s. Xe chuyển động theo tỉ lệ."]
  };
  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2, extra) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"' +
      (extra || "") + "/>";
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "start") + '">' + s +
      "</text>";
  }
  function rect(c, x, y, w, h, extra) {
    return '<rect class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" width="' + f(w) + '" height="' + f(h) + '"' +
      (extra || "") + "/>";
  }
  function circ(c, x, y, r) {
    return '<circle class="' + c + '" cx="' + f(x) + '" cy="' + f(y) + '" r="' + f(r) + '"/>';
  }
  function poly(c, pts, extra) {
    return '<polygon class="' + c + '" points="' + pts.map(function (p) { return f(p[0]) + "," + f(p[1]); }).join(" ") +
      '"' + (extra || "") + "/>";
  }
  // the class of an arrow head: the classes of thin lines have no fill, so their heads take the ink or the accent
  function headClass(c) {
    if (/vel|force|fill/.test(c)) return c + " head";
    return (/path/.test(c) ? "fill-a" : "fill-ink") + " head";
  }
  function arrow(c, x1, y1, x2, y2, hd) {   // a thin arrow with a full head, along a line
    var n = Math.abs(x2 - x1);
    if (n < 0.5) return "";
    var s = x2 > x1 ? 1 : -1, h = Math.min(hd, n), bx = x2 - s * h;
    return ln(c, x1, y1, bx, y2) + poly(headClass(c), [[x2, y2], [bx, y2 - hd * 0.5], [bx, y2 + hd * 0.5]]);
  }
  var OPEN = ' style="fill:var(--paper, #fff);stroke:var(--accent, #a1381b);stroke-width:1.4;stroke-linejoin:round"';
  function openArrow(x1, x2, y) {           // the open arrow of a velocity: an outline with a white inside
    var n = Math.abs(x2 - x1);
    if (n < 0.5) return "";
    var s = x2 > x1 ? 1 : -1, h = Math.min(10, n), w = 2.6, hw = 6.5, bx = x2 - s * h;
    return poly("", [[x1, y - w], [bx, y - w], [bx, y - hw], [x2, y], [bx, y + hw], [bx, y + w], [x1, y + w]], OPEN);
  }
  function car(x, y, face) {                // y is the level of the road; face is +1 for a car that faces right
    return poly("fill-a", [[x - 15 * face, y - 15], [x + 13 * face, y - 15], [x + 15 * face, y - 10],
      [x + 15 * face, y - 5], [x - 15 * face, y - 5]]) +
      poly("soft", [[x - 9 * face, y - 15], [x - 7 * face, y - 22], [x + 3 * face, y - 22], [x + 8 * face, y - 15]]) +
      circ("body", x - 8, y - 4, 3.6) + circ("body", x + 8, y - 4, 3.6);
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function sign(x) { return x > 0 ? " &gt; 0" : x < 0 ? " &lt; 0" : " = 0"; }

  // the distance that a car has covered at the time t: up is +1 for a car that speeds up, -1 for one that brakes,
  // and a car that brakes stops at ts and stays there
  function dist(V, A, up, t) {
    if (up > 0) return V * t + 0.5 * A * t * t;
    var tr = Math.min(t, V / A);
    return V * tr - 0.5 * A * tr * tr;
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var V = v.v0, A = v.a, t = v.t, ts = V / A, stopped = t >= ts - TOL, tr = stopped ? ts : t;
      var say = t <= TOL ? "start" : stopped ? "stopped" : "move";
      return {
        vL: V + A * t, vR: stopped ? 0 : V - A * t, dL: V * t + 0.5 * A * t * t, dR: V * tr - 0.5 * A * tr * tr,
        ts: ts, stopped: stopped ? 1 : 0, say: say
      };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi" ? 1 : 0, out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      var K = RW / ROAD;
      out.push(ln("grid", 300, 8, 300, 284), ln("grid", 12, 143, 588, 143));
      PANELS.forEach(function (p) {
        var ox = p[0], oy = p[1], sv = p[2], speedUp = sv * p[3] > 0, up = speedUp ? 1 : -1;
        var x0 = sv > 0 ? START : ROAD - START;
        function px(d) { return ox + RX + K * (x0 + sv * d); }
        var vel = sv * (speedUp ? m.vL : m.vR), acc = speedUp ? sv : (m.stopped ? 0 : -sv);
        var cx = px(dist(v.v0, v.a, up, v.t)), yr = oy + 100;
        // the road, the dots of the whole seconds and the axis x
        out.push(rect("ground", ox + RX - 6, yr, RW + 12, 10));
        for (var k = 0; k <= Math.floor(v.t + TOL); k++) out.push(circ("dot", px(dist(v.v0, v.a, up, k)), yr + 5, 2.3));
        out.push(arrow("axis", ox + RX - 8, oy + 124, ox + RX + RW + 14, oy + 124, 7));
        out.push(tx("lab", ox + RX + RW + 19, oy + 128, it("x")));
        out.push(car(cx, yr, sv));
        // the arrows over the car: the open arrow of v and the thin arrow of a
        if (acc !== 0) {
          out.push(arrow("vel", cx - acc * LA / 2, oy + 46, cx + acc * LA / 2, oy + 46, 7));
          out.push(tx("lab", cx + acc * (LA / 2 + 4), oy + 50, it("a"), acc > 0 ? "start" : "end"));
        }
        if (vel !== 0) {
          var hl = Math.abs(vel) * KV / 2, s = vel > 0 ? 1 : -1;
          out.push(openArrow(cx - s * hl, cx + s * hl, oy + 68));
          out.push(tx("lab a", cx + s * (hl + 4), oy + 72, it("v"), s > 0 ? "start" : "end"));
        }
        // the words: the signs at this time, and what the speed does
        var w = vel === 0 ? WORDS.rest[vi] : vel * acc > 0 ? WORDS.up[vi] : WORDS.down[vi];
        out.push(tx("lab", ox + 150, oy + 22, it("v") + sign(vel) + " " + WORDS.and[vi] + " " + it("a") + sign(acc) +
          ": " + w, "middle"));
      });
      out.push(tx("num", 300, 298, WORDS.dots[vi], "middle"));
      return out.join("");
    }
  };
})());
