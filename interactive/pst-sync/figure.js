/* R1, chapter 2, fig:pst-sync. Einstein's rule step by step, as figs/R1/r1-02-sync.py: four rows, (a) A sends,
   (b) B reflects, (c) A receives, (d) B is set. Clocks A and B stand on a line, 230 px for 3 km, so the gap is to
   scale. Clock B starts with the offset b; light takes T = d/c each way. Each row gives the readings of the two
   clocks at that moment, A to the left and B to the right; the flash is a dot with an arrow for its direction. The
   start values d = 3.0 km, b = 4.0 us are the still picture. */
phbFigure("pst-sync", (function () {
  var W = 500, H = 320, C = 299.792458, XA = 130, K = 230 / 3, R = 8;
  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function sub(s) { return '<tspan class="sub" dy="3">' + s + '</tspan><tspan dy="-3">\u200a</tspan>'; }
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

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var T = v.d * 1000 / C, t2 = v.b + T, t4 = 2 * T, mid = t4 / 2, delta = t2 - mid;
      var say = Math.abs(v.b) < 1e-9 ? "synced" : v.b > 0 ? "ahead" : "behind";
      return { T: T, t2: t2, t4: t4, mid: mid, delta: delta, say: say };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", XB = XA + K * v.d;
      function n(x, d) {
        var s = Number(x).toFixed(d);
        if (s.charAt(0) === "-") { s = /[1-9]/.test(s) ? "\u2212" + s.slice(1) : s.slice(1); }
        return vi ? s.replace(".", ",") : s;
      }
      function us(x) { return n(x, 1) + " µs"; }
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      out.push(tx("num", 10, 18, vi ? "A và B cách nhau " + n(v.d, 1) + " km; ánh sáng đi mỗi chiều mất " + us(m.T)
        : "A and B are " + n(v.d, 1) + " km apart; light takes " + us(m.T) + " each way", "start"));
      var rows = vi ? ["(a) A gửi", "(b) B phản xạ", "(c) A nhận", "(d) B được chỉnh"]
        : ["(a) A sends", "(b) B reflects", "(c) A receives", "(d) B is set"];
      // the readings of A and B in each row, and where the flash is (0 at A, 1 at B) and where it goes
      var reads = [
        [it("t") + sub("1") + " = 0", us(v.b), 0, 1],
        [us(m.T), it("t") + sub("2") + " = " + us(m.t2), 1, -1],
        [it("t") + sub("4") + " = " + us(m.t4), us(v.b + 2 * m.T), 0, 0],
      ];
      rows.forEach(function (name, k) {
        var y0 = 32 + 72 * k, yc = y0 + 38;
        out.push(tx("num", 10, y0 + 12, name, "start"));
        out.push(ln("muted", XA, yc, XB, yc));
        out.push(circ("line", XA, yc, R), circ("line", XB, yc, R));
        out.push(tx("lab", XA, yc - R - 5, "A"), tx("lab", XB, yc - R - 5, "B"));
        if (k < 3) {
          var r = reads[k], xf = r[2] === 0 ? XA : XB;
          out.push(tx("num", XA - R - 6, yc + 4, r[0], "end"), tx("num", XB + R + 6, yc + 4, r[1], "start"));
          out.push(circ("dot-a", xf, yc, 3.5));
          if (r[3] !== 0) { out.push(arrow("vel", xf, yc + 14, xf + r[3] * Math.min(30, XB - XA), yc + 14)); }
        } else {
          out.push(tx("num", XA - R - 6, yc + 4, (vi ? "điểm giữa " : "midpoint ") + us(m.mid), "end"));
          var word = m.say === "synced" ? (vi ? "khớp" : "in step") : m.say === "ahead" ? (vi ? "chỉnh lùi" : "set back")
            : (vi ? "chỉnh tiến" : "set forward");
          out.push(tx("num", XB + R + 6, yc + 4, it("δ") + " = " + us(m.delta), "start"));
          out.push(tx("lab vel", XB + R + 6, yc + 20, word, "start"));
        }
      });
      return out.join("");
    },
  };
})());
