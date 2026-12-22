/* S14, chapter 6, fig:inr-bus-frames. A bus 12 m long at V = 12 m/s brakes at A; a toy cart with light, free wheels
   on its floor keeps its velocity along the road until it reaches the front wall (BUS of figs/S14/_s14_06a.py,
   ex:inr-cart-bus). Exercise 4: the front of the cart starts GAP = 6.0 m behind the front wall, so it reaches the
   wall when A t²/2 = GAP; from then on the wall pushes it and it moves with the bus.
   The drawing is the still figs/S14/s14-06-bus-frames.py: rows at the times 0, t/2 and t, to scale in metres (SX px
   for each), the bus cut open, the cart drawn larger than a real toy (CW by CH), open arrows for the velocity, KV
   metres of arrow for each m/s, and a dotted line through the cart. The frame of the road has the road hatched and
   the bus moving; the frame of a seat has the bus standing still on a plain line. The still draws the velocity of the
   cart inside the bus; here it is drawn just over the roof, under the arrow of the bus, so that it never crosses the
   front wall when the cart comes near it. */
phbFigure("inr-bus-frames", (function () {
  var V = 12, L = 12, BH = 3, GAP = 6, CW = 1.4, CH = 0.6, KV = 0.25, RW = 0.55, TOL = 1e-9;
  var W = 500, H = 282, SX = 12.5, XR = 66, ROW = 82, Y0 = 82;
  var IN0 = 0.08 * L, IN1 = L - 0.16 * BH;       // the inside of the bus, from its rear
  var C0 = IN1 - GAP - CW / 2;                    // the middle of the cart at the start, from the rear of the bus

  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function poly(c, pts, extra) {
    return '<polygon class="' + c + '" points="' + pts.map(function (p) { return f(p[0]) + "," + f(p[1]); }).join(" ") +
      '"' + (extra || "") + "/>";
  }
  // an open arrow to the right, from x0, n px long, on the height y
  function open(c, x0, n, y) {
    var hl = Math.min(7, 0.6 * n), w = 2.2, x1 = x0 + n;
    return poly(c, [[x0, y - w], [x1 - hl, y - w], [x1 - hl, y - 5], [x1, y], [x1 - hl, y + 5], [x1 - hl, y + w],
      [x0, y + w]]);
  }
  // the motion: the rear of the bus, its velocity, and the cart, from the road, at the time s
  function state(A, s) {
    var ts = V / A, tw = Math.sqrt(2 * GAP / A), u = Math.min(s, ts);
    var xb = V * u - 0.5 * A * u * u, vb = Math.max(0, V - A * s), wall = s >= tw - TOL;
    var d = wall ? GAP : 0.5 * A * s * s;
    return { xb: xb, vb: vb, d: d, vc: wall ? vb : V, wall: wall, tw: tw };
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var seat = v.frame > 0.5, s = state(v.A, v.t), start = v.t < TOL;
      var kind = start ? "start-" : s.wall ? "wall-" : "", say = kind ? kind + (seat ? "seat" : "road") :
        seat ? "seat" : "road";
      return { vc: seat ? s.vc - s.vb : s.vc, vb: seat ? 0 : s.vb, d: s.d, tw: s.tw, say: say };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi" ? 1 : 0, seat = v.frame > 0.5;
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], dots = [];
      // in the frame of a seat the bus stands in the middle of the drawing
      var X0 = seat ? W / 2 - SX * L / 2 : XR;
      [0, v.t / 2, v.t].forEach(function (s, k) {
        var st = state(v.A, s), y = Y0 + k * ROW, xb = seat ? 0 : st.xb;
        var px = function (x) { return X0 + SX * x; };
        var b = y - SX * RW, top = b - SX * BH, floor = b - SX * 0.22 * BH, i;
        // the road, or the line under the bus
        if (seat) {
          out.push(ln("line", px(-0.8), y, px(L + 0.8), y));
        } else {
          out.push(ln("line", px(-0.8), y, W - 2, y));
          for (i = px(-0.8) + 6; i <= W - 2; i += 9) out.push(ln("tick", i, y, i - 5, y + 6));
        }
        out.push(tx("lab", 58, y - 22, '<tspan class="it">t</tspan> = ' + (s === 0 ? "0" : t.num(s, 2) + " s"), "end"));
        // the bus, cut open, on two wheels
        out.push(poly("ground", [[px(xb), b], [px(xb + L), b], [px(xb + L), b - SX * 0.55 * BH],
          [px(xb + L - 0.12 * BH), top], [px(xb), top]], ' style="stroke:var(--ink,#1a1a1a)"'));
        out.push(poly("body", [[px(xb + IN0), floor], [px(xb + IN1), floor], [px(xb + IN1), b - SX * 0.92 * BH],
          [px(xb + IN0), b - SX * 0.92 * BH]]));
        [0.2 * L, 0.8 * L].forEach(function (w) {
          out.push('<circle class="fill-ink" cx="' + f(px(xb + w)) + '" cy="' + f(y - SX * RW) + '" r="' + f(SX * RW) +
            '"/><circle class="body" cx="' + f(px(xb + w)) + '" cy="' + f(y - SX * RW) + '" r="' + f(0.4 * SX * RW) +
            '"/>');
        });
        // the cart, its middle at C0 + d from the rear of the bus
        var xc = xb + C0 + st.d, r = 0.16;
        out.push(poly("soft", [[px(xc - CW / 2), floor - SX * 2 * r], [px(xc + CW / 2), floor - SX * 2 * r],
          [px(xc + CW / 2), floor - SX * CH], [px(xc - CW / 2), floor - SX * CH]], ' style="stroke:var(--ink,#1a1a1a)"'));
        [xc - CW / 2 + 0.3, xc + CW / 2 - 0.3].forEach(function (w) {
          out.push('<circle class="body" cx="' + f(px(w)) + '" cy="' + f(floor - SX * r) + '" r="' + f(SX * r) + '"/>');
        });
        dots.push([px(xc), floor - SX * (CH + 0.1)]);
        // the velocities in this frame: the bus on top, the cart under it, from the middle of the cart
        var vb = seat ? 0 : st.vb, vc = seat ? st.vc - st.vb : st.vc;
        if (vb > TOL) out.push(open("body", px(xb + 0.5), SX * KV * vb, top - 19));
        if (vc > TOL) out.push(open("soft", px(xc), SX * KV * vc, top - 7));
      });
      out.push('<polyline class="path" points="' + dots.map(function (p) { return f(p[0]) + "," + f(p[1]); })
        .join(" ") + '" style="fill:none;stroke-width:1;stroke-dasharray:1.5 3"/>');
      // what the panel shows, and the two arrows
      var yl = H - 14;
      out.push(tx("lab", 14, yl, seat ? (vi ? "Nhìn từ một chỗ ngồi trong xe buýt" : "Seen from a seat in the bus")
        : (vi ? "Nhìn từ mặt đường" : "Seen from the road"), "start"));
      out.push(open("body", 236, 22, yl - 4), tx("num", 264, yl, vi ? "vận tốc xe buýt" : "velocity of the bus", "start"));
      out.push(open("soft", 366, 22, yl - 4), tx("num", 394, yl, vi ? "vận tốc xe đẩy" : "velocity of the cart", "start"));
      return out.join("");
    }
  };
})());
