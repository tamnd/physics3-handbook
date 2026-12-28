/* E2, chapter 1, fig:ckt-load-line. A lamp rated 6.0 V and 0.30 A, modelled as I = 0.30 A (V/6.0 V)^0.6, on a source
   V_s through a resistor R, as the still program figs/E2/e2-01-load-line.py. The load line V = V_s - I R meets the
   curve of the lamp at the operating point, found by bisection on V. The dashed line through the origin is a fixed
   resistor of 20 ohm, the lamp at its rated point. The start values V_s = 9.0 V and R = 10 ohm give the rated point,
   0.30 A and 6.0 V, of the still picture. */
phbFigure("ckt-load-line", (function () {
  var W = 400, H = 240, X0 = 52, X1 = 352, Y0 = 200, Y1 = 22, IMAX = 1.0, VMAX = 12;

  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function circ(c, x, y, r) { return '<circle class="' + c + '" cx="' + f(x) + '" cy="' + f(y) + '" r="' + f(r) + '"/>'; }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function sub(s) { return '<tspan class="sub" dy="3">' + s + '</tspan><tspan dy="-3">\u200b</tspan>'; }
  function X(i) { return X0 + (X1 - X0) * i / IMAX; }
  function Y(v) { return Y0 - (Y0 - Y1) * v / VMAX; }
  function lampI(v) { return 0.30 * Math.pow(Math.max(v, 0) / 6.0, 0.6); }
  function lampV(i) { return 6.0 * Math.pow(Math.max(i, 0) / 0.30, 1 / 0.6); }
  // The labels that move take the first of their places that keeps clear of the lines and of the labels already
  // placed. CH and TH are the width of a character and the height of a line of text, in the units of the view.
  var CH = 6.2, TH = 10;
  function plain(s) { return s.replace(/<[^>]*>/g, "").replace(/&#?\w+;/g, "x"); }
  function boxOf(x, y, s, anchor) {
    var w = plain(s).length * CH, a = anchor === "end" ? x - w : anchor === "start" ? x : x - w / 2;
    return [a, y - TH + 1, a + w, y + 2];
  }
  function placer(x0, y0, x1, y1) {
    var pts = [], boxes = [];
    function hits(b) {
      var k, o;
      if (b[0] < x0 || b[2] > x1 || b[1] < y0 || b[3] > y1) { return true; }
      for (k = 0; k < pts.length; k++) {
        if (pts[k][0] > b[0] - 2 && pts[k][0] < b[2] + 2 && pts[k][1] > b[1] - 2 && pts[k][1] < b[3] + 2) { return true; }
      }
      for (k = 0; k < boxes.length; k++) {
        o = boxes[k];
        if (b[0] < o[2] + 2 && o[0] < b[2] + 2 && b[1] < o[3] + 2 && o[1] < b[3] + 2) { return true; }
      }
      return false;
    }
    return {
      line: function (xa, ya, xb, yb) {
        var n = Math.ceil(Math.max(Math.abs(xb - xa), Math.abs(yb - ya)) / 2) + 1, k;
        for (k = 0; k <= n; k++) { pts.push([xa + (xb - xa) * k / n, ya + (yb - ya) * k / n]); }
      },
      take: function (b) { boxes.push(b); },
      // cands is a list of [x, y, anchor]; the first free one is taken, else null
      find: function (s, cands) {
        var k, b;
        for (k = 0; k < cands.length; k++) {
          b = boxOf(cands[k][0], cands[k][1], s, cands[k][2]);
          if (!hits(b)) { boxes.push(b); return cands[k]; }
        }
        return null;
      },
    };
  }
  // the places round a point, the nearest first: to the right with text-anchor start, to the left with end
  function around(x, y) {
    var c = [], dx = [8, 20, 35, 50, 70, -8, -20, -35], dy = [4, -8, 16, -20, 28, -32, 40], i, j;
    for (i = 0; i < dx.length; i++) {
      for (j = 0; j < dy.length; j++) { c.push([x + dx[i], y + dy[j], dx[i] > 0 ? "start" : "end", Math.hypot(dx[i], dy[j] - 4)]); }
    }
    return c.sort(function (a, b) { return a[3] - b[3]; });
  }
  // the crossing of the lamp with the load line V = vs - I r, by bisection on V
  function operate(vs, r) {
    var lo = 0, hi = vs, k, v;
    for (k = 0; k < 200; k++) {
      v = (lo + hi) / 2;
      if (lampI(v) > (vs - v) / r) { hi = v; } else { lo = v; }
    }
    v = (lo + hi) / 2;
    return [v, lampI(v)];
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var p = operate(v.vs, v.r), V = p[0], I = p[1];
      return { V: V, I: I, P: V * I, say: V > 6.05 ? "over" : V < 5.95 ? "under" : "rated" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], k, pts;
      out.push(ln("axis", X0, Y0, X1 + 10, Y0), ln("axis", X0, Y0, X0, Y1 - 8));
      for (k = 0; k <= 4; k++) {
        out.push(ln("tick", X(k / 4), Y0, X(k / 4), Y0 + 4), tx("num", X(k / 4), Y0 + 15, t.num(k / 4, 2)));
      }
      for (k = 0; k <= 12; k += 2) {
        out.push(ln("tick", X0 - 4, Y(k), X0, Y(k)), tx("num", X0 - 6, Y(k) + 3.5, t.num(k, 0), "end"));
      }
      out.push(tx("lab", X0 - 4, Y1 - 12, it("V") + " (V)", "end"), tx("lab", X1 + 10, Y0 + 30, it("I") + " (A)", "end"));
      var P = placer(X0 + 2, 2, W - 2, Y0 - 2), iTop = lampI(VMAX), iEnd = Math.min(v.vs / v.r, IMAX), q;
      // the fixed resistor of 20 ohm, dashed
      out.push(ln("alt", X(0), Y(0), X(0.6), Y(12)), tx("lab", X(0.6) + 4, Y(12) + 10, "20 Ω", "start"));
      P.line(X(0), Y(0), X(0.6), Y(12));
      P.take(boxOf(X(0.6) + 4, Y(12) + 10, "20 Ω", "start"));
      // the lamp, drawn up to the top of the plot
      pts = [];
      for (k = 0; k <= 100; k++) {
        var i = iTop * k / 100;
        pts.push(f(X(i)) + "," + f(Y(lampV(i))));
        if (k > 0) { P.line(X(iTop * (k - 1) / 100), Y(lampV(iTop * (k - 1) / 100)), X(i), Y(lampV(i))); }
      }
      out.push('<polyline class="path" points="' + pts.join(" ") + '"/>');
      out.push(tx("lab a", X(0.36) - 4, Y(10.6), vi ? "bóng đèn" : "lamp", "end"));
      P.take(boxOf(X(0.36) - 4, Y(10.6), vi ? "bóng đèn" : "lamp", "end"));
      // the load line, cut at the edge of the plot, and the operating point
      out.push(ln("line", X(0), Y(v.vs), X(iEnd), Y(v.vs - v.r * iEnd)));
      P.line(X(0), Y(v.vs), X(iEnd), Y(v.vs - v.r * iEnd));
      out.push(ln("ref", X(m.I), Y0, X(m.I), Y(m.V)), circ("dot-a", X(m.I), Y(m.V), 3.6));
      P.line(X(m.I), Y0, X(m.I), Y(m.V));
      P.take([X(m.I) - 4, Y(m.V) - 4, X(m.I) + 4, Y(m.V) + 4]);
      // the label of the point first, then the label of the load line along the line, above it or below it
      var lab = "(" + t.num(m.I, 3) + " A" + (vi ? "; " : ", ") + t.num(m.V, 2) + " V)";
      q = P.find(lab, around(X(m.I), Y(m.V))) || [X(m.I) + 8, Y(m.V) + 4, "start"];
      out.push(tx("lab", q[0], q[1], lab, q[2]));
      var name = it("V") + sub("s") + " = " + t.num(v.vs, 1) + " V", along = [];
      for (k = 0; k <= 18; k++) {
        var ia = iEnd * k / 20;
        along.push([X(ia) + 6, Y(v.vs - v.r * ia) - 6, "start"], [X(ia) + 6, Y(v.vs - v.r * ia) + 14, "start"]);
      }
      // a short line near the origin has no room along it: then the label goes near its start, or is left out
      q = P.find(name, along.concat(around(X(0), Y(v.vs)).filter(function (c) { return c[2] === "start"; })));
      if (q) { out.push(tx("lab", q[0], q[1], name, q[2])); }
      return out.join("");
    },
  };
})());
