/* S14, chapter 8, fig:trd-fbd-steps (sec:trd-fbd). The free-body diagram of a book that a hand pushes along a table,
   built in the five steps of the section, as in the still figs/S14/s14-08-fbd-steps.py. The book has the mass
   0.80 kg and slides to the right; the friction of the table is 3.0 N (made-up value), and the push of the table is
   equal to the weight m g (g = 9.81 m/s^2). The reader sets the step and the push P of the hand. (a) The scene. From
   step 1 the dashed oval around the book; from step 2 the accent dots where the oval cuts the hand and the table.
   (b) Step 2: the list of the bodies that act on the book. From step 3 the dot with the four accent force arrows,
   10 px per newton; from step 4 their names and sizes; at step 5 the thin ink arrow of the acceleration
   a = (P - 3.0 N)/0.80 kg beside the diagram, 8 px per m/s^2. */
phbFigure("trd-fbd-builder", (function () {
  var W = 600, H = 252, M = 0.8, G = 9.81, FR = 3, K = 10, KA = 8, DX = 410, DY = 118, TY = 120;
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
  function poly(c, p) {
    return '<polygon class="' + c + '" points="' + p.map(function (q) { return f(q[0]) + "," + f(q[1]); }).join(" ") +
      '"/>';
  }
  function circ(c, x, y, r) { return '<circle class="' + c + '" cx="' + f(x) + '" cy="' + f(y) + '" r="' + f(r) + '"/>'; }
  // an arrow from (x1, y1) to (x2, y2), level or upright, with a full head
  function arrow(c, x1, y1, x2, y2, hd) {
    var dx = x2 - x1, dy = y2 - y1, n = Math.sqrt(dx * dx + dy * dy);
    if (n < 0.5) return "";
    var ux = dx / n, uy = dy / n, h = Math.min(hd, n), bx = x2 - ux * h, by = y2 - uy * h, w = hd * 0.4;
    return ln(c, x1, y1, bx, by) + poly(c + " head", [[x2, y2], [bx - uy * w, by + ux * w], [bx + uy * w, by - ux * w]]);
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var net = v.P - FR, a = net / M, say;
      if (v.s < 1.5) say = "choose";
      else if (v.s < 2.5) say = "find";
      else if (v.s < 3.5) say = "dot";
      else if (v.s < 4.5) say = "name";
      else if (Math.abs(net) < 1e-9) say = "steady";
      else say = net > 0 ? "speeds-up" : "slows";
      return { Fnet: net, a: a, wt: M * G, say: say };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi" ? 1 : 0, out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      var s = Math.round(v.s), P = v.P, wt = m.wt;
      function nn(x) { return t.num(x, 1) + " N"; }
      // (a) the scene: the table, the book, the arm and the fist
      out.push(rect("ground", 20, TY, 220, 7), rect("ground", 32, TY + 7, 6, 80), rect("ground", 222, TY + 7, 6, 80));
      out.push(rect("body", 110, TY - 16, 80, 16), ln("tick", 114, TY - 6, 186, TY - 6));
      out.push(ln("line", 68, 36, 100, 106, ' style="stroke-width:5"'), rect("body", 97, TY - 15, 11, 13, ' rx="3"'));
      if (s >= 1) {
        out.push('<ellipse class="ref" cx="150" cy="' + f(TY - 8) + '" rx="54" ry="20"/>');
        out.push(tx("lab", 160, TY - 34, vi ? "vật: quyển sách" : "the body: the book", "middle"));
      }
      if (s >= 2) {
        // the oval cuts the fist at its left and the table top on both sides of the book
        var cx = 150 - 54 * Math.sqrt(1 - Math.pow(8 / 20, 2));
        out.push(circ("dot-a", 99, TY - 8, 3), circ("dot-a", cx, TY, 3), circ("dot-a", 300 - cx, TY, 3));
        out.push(tx("lab a", 94, TY - 4, vi ? "tay" : "hand", "end"));
        out.push(tx("lab a", 150, TY + 22, vi ? "mặt bàn" : "table", "middle"));
      }
      // (b) step 2: the bodies that act on the book
      if (s === 2) {
        var rows = vi ? ["Trái Đất: trọng lượng", "mặt bàn: một lực đẩy và lực ma sát", "tay: một lực đẩy"]
          : ["the Earth: the weight", "the table: a push and friction", "the hand: a push"];
        out.push(tx("lab", 300, 66, vi ? "Các vật tác dụng lên quyển sách:" : "Bodies that act on the book:"));
        rows.forEach(function (r, i) { out.push(tx("lab", 312, 90 + 20 * i, r)); });
      }
      // from step 3: the dot and the four forces, to scale
      if (s >= 3) {
        out.push(arrow("force", DX, DY, DX, DY - K * wt, 7), arrow("force", DX, DY, DX, DY + K * wt, 7));
        out.push(arrow("force", DX, DY, DX + K * P, DY, 7), arrow("force", DX, DY, DX - K * FR, DY, 7));
        out.push(circ("dot", DX, DY, 2.8));
      }
      if (s >= 4) {
        out.push(tx("lab", DX + 7, DY - K * wt + 8, vi ? "lực đẩy của mặt bàn" : "push of the table"));
        out.push(tx("lab", DX + 7, DY - K * wt + 21, nn(wt)));
        out.push(tx("lab", DX + 7, DY + K * wt - 6, vi ? "trọng lượng" : "weight"));
        out.push(tx("lab", DX + 7, DY + K * wt + 7, nn(wt)));
        out.push(tx("lab", DX + K * P + 6, DY - 3, vi ? "lực đẩy của tay" : "push of the hand"));
        out.push(tx("lab", DX + K * P + 6, DY + 11, nn(P)));
        out.push(tx("lab", DX - K * FR - 6, DY - 3, vi ? "lực ma sát của mặt bàn" : "friction of the table", "end"));
        out.push(tx("lab", DX - K * FR - 6, DY + 11, nn(FR), "end"));
      }
      // step 5: the acceleration, beside the diagram and not from the dot
      if (s >= 5) {
        var ax = 320, ay = 222;
        if (Math.abs(m.a) > 1e-9) out.push(arrow("vel", ax, ay, ax + KA * m.a, ay, 6));
        else out.push(circ("dot", ax, ay, 2));
        out.push(tx("lab", ax + KA * m.a / 2, ay - 8, '<tspan class="it">a</tspan> = ' + t.num(m.a, 2) + " m/s²", "middle"));
      }
      out.push(tx("lab", 130, H - 6, "(a)", "middle"), tx("lab", DX, H - 6, "(b)", "middle"));
      return out.join("");
    }
  };
})());
