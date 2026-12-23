/* B1, chapter 9, fig:mus-lab-fit. The pitch of a string against the square root of its tension, as in the lab.
   The reader sets the tension F_T, the length L and the mass per length mu. By eq:mus-fundamental the pitch is
   f_1 = sqrt(F_T)/(2 L sqrt(mu)), a line through zero in this graph with the slope 1/(2 L sqrt(mu)); the line is
   drawn up to 60 N and the dot sits at the tension of the slider. The five open circles are the simulated readings
   of the lab (L = 600 mm, mu = 1.150 g/m in the model), g = 9.81 m/s^2. The note is the nearest one of equal
   temperament, k = round(12 log2(f_1/440 Hz)) steps from A4 (eq:mus-equal). The vertical axis takes the next
   hundred hertz above the highest pitch of the line. */
phbFigure("mus-tension", (function () {
  var G = 9.81, FMAX = 60, W = 480, H = 280, X0 = 58, X1 = 420, YB = 232, YT = 30, XM = 8;
  var LAB = [[1.42, 91.2], [2.40, 119.4], [3.41, 142.9], [4.43, 162.9], [5.40, 179.6]];
  var NAMES = ["C", "C♯", "D", "D♯", "E", "F", "F♯", "G", "G♯", "A", "A♯", "B"];

  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function sub(s, after) {
    return '<tspan class="sub" dy="3">' + s + '</tspan><tspan dy="-3">' + (after || "\u200b") + "</tspan>";
  }
  function sup(s) { return '<tspan class="sup" dy="-4">' + s + '</tspan><tspan dy="4">\u200b</tspan>'; }
  function pitch(ft, L, mu) { return Math.sqrt(ft) / (2 * L * Math.sqrt(mu)); }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var L = v.L / 1000, mu = v.mu / 1000, f1 = pitch(v.F, L, mu);
      var k = Math.round(12 * Math.log2(f1 / 440)), i = ((k + 9) % 12 + 12) % 12, oct = 4 + Math.floor((k + 9) / 12);
      return {
        f: f1, s: 1 / (2 * L * Math.sqrt(mu)), k: k, fn: 440 * Math.pow(2, k / 12), note: NAMES[i] + oct,
        say: "note"
      };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], k;
      var ymax = 100 * Math.ceil(m.s * Math.sqrt(FMAX) / 100 + 1e-9), step = ymax > 400 ? 100 : 50;
      function PX(x) { return X0 + (X1 - X0) * x / XM; }
      function PY(y) { return YB - (YB - YT) * y / ymax; }
      for (k = step; k <= ymax + 1e-9; k += step) {
        out.push(ln("grid", X0, PY(k), X1, PY(k)), tx("num", X0 - 5, PY(k) + 4, t.num(k, 0), "end"));
      }
      for (k = 0; k <= XM; k += 2) {
        out.push(ln("tick", PX(k), YB, PX(k), YB + 4), tx("num", PX(k), YB + 17, t.num(k, 0)));
      }
      out.push(tx("num", X0 - 5, YB + 4, "0", "end"));
      out.push(ln("axis", X0, YB, X1 + 8, YB), ln("axis", X0, YB, X0, YT - 10));
      out.push(tx("num", X0 + 4, YT - 14, it("f") + sub("1", " (Hz)"), "start"));
      out.push(tx("num", X1 + 8, YB + 34, "√" + it("F") + sub("T", " (N" + sup("1/2") + ")"), "end"));
      var xe = Math.sqrt(FMAX);
      out.push('<line class="path" x1="' + f(PX(0)) + '" y1="' + f(PY(0)) + '" x2="' + f(PX(xe)) + '" y2="' +
        f(PY(m.s * xe)) + '"/>');
      LAB.forEach(function (r) {
        out.push('<circle class="soft" cx="' + f(PX(Math.sqrt(r[0] * G))) + '" cy="' + f(PY(r[1])) + '" r="3.5"/>');
      });
      var xd = PX(Math.sqrt(v.F)), yd = PY(m.f);
      out.push(ln("ref", xd, YB, xd, yd), '<circle class="dot-a" cx="' + f(xd) + '" cy="' + f(yd) + '" r="4.5"/>');
      out.push(tx("lab", xd - 8, yd - 8, t.num(m.f, 1) + " Hz", "end"));
      out.push(tx("num", X0 + 10, YT + 22, vi ? "vòng tròn: bài thực hành, mô phỏng" : "circles: the lab, simulated", "start"));
      return out.join("");
    },
  };
})());
