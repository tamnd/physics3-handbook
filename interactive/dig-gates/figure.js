/* E2, chapter 8, fig:dig-gates. The six gates of figs/E2/e2-08-gates.py, NOT, AND, OR in the upper row and NAND,
   NOR, XOR in the lower, with the inputs A and B of the sliders. A wire at 1 is drawn in the colour of the accent and
   a wire at 0 in grey; the value is written at each input and at each output. The shapes follow figs/E2/_e2_08.gate:
   AND a flat back and a half circle in front, OR a back curved in by 0.16 of the height and a pointed front, XOR a
   second curve behind the back, and a bubble on the output for NOT, NAND and NOR. NOT takes A only. */
phbFigure("dig-gates", (function () {
  var W = 400, H = 224, S = 40;                  // the room, and the height of a gate
  var CELLS = [["NOT", 66, 62], ["AND", 200, 62], ["OR", 334, 62], ["NAND", 66, 164], ["NOR", 200, 164],
    ["XOR", 334, 164]];

  function f(x) { return Number(x).toFixed(2); }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function wire(on, x1, y1, x2, y2) {
    return '<line class="' + (on ? "path" : "muted") + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) +
      '" y2="' + f(y2) + '"/>';
  }
  function value(kind, a, b) {
    var v = { NOT: 1 - a, AND: a & b, OR: a | b, NAND: 1 - (a & b), NOR: 1 - (a | b), XOR: a ^ b };
    return v[kind];
  }
  // one gate with its back centred on (x, y); gives the svg and the x of the end of its output
  function gate(kind, x, y) {
    var h = S, out = [], d, w, b = 0.16 * h, rb = 0.075 * h, bub = /^(NOT|NAND|NOR)$/.test(kind);
    if (kind === "NOT") {
      h = 0.8 * S; w = 0.8 * S;
      d = "M" + f(x) + "," + f(y - h / 2) + " L" + f(x + w) + "," + f(y) + " L" + f(x) + "," + f(y + h / 2) + " Z";
    } else if (kind === "AND" || kind === "NAND") {
      w = h;
      d = "M" + f(x) + "," + f(y - h / 2) + " H" + f(x + w - h / 2) + " A" + f(h / 2) + "," + f(h / 2) +
        " 0 0 1 " + f(x + w - h / 2) + "," + f(y + h / 2) + " H" + f(x) + " Z";
    } else {
      w = 1.1 * h;
      d = "M" + f(x) + "," + f(y - h / 2) + " Q" + f(x + 0.55 * w) + "," + f(y - h / 2) + " " + f(x + w) + "," +
        f(y) + " Q" + f(x + 0.55 * w) + "," + f(y + h / 2) + " " + f(x) + "," + f(y + h / 2) + " Q" + f(x + 2 * b) +
        "," + f(y) + " " + f(x) + "," + f(y - h / 2) + " Z";
    }
    out.push('<path class="body" d="' + d + '"/>');
    if (kind === "XOR") {
      var s = x - 0.13 * h;
      out.push('<path class="line" fill="none" d="M' + f(s) + "," + f(y + h / 2) + " Q" + f(s + 2 * b) + "," + f(y) +
        " " + f(s) + "," + f(y - h / 2) + '"/>');
    }
    var xo = x + w;
    if (bub) {
      out.push('<circle class="body" cx="' + f(xo + rb) + '" cy="' + f(y) + '" r="' + f(rb) + '"/>');
      xo += 2 * rb;
    }
    return { svg: out.join(""), xo: xo, back: function (yy) {
      return /OR$/.test(kind) ? x + b * (1 - Math.pow(2 * (yy - y) / h, 2)) + (kind === "XOR" ? -0.13 * h : 0) : x;
    } };
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var a = v.a, b = v.b;
      var say = a + b === 0 ? "none" : (a + b === 1 ? "one" : "both");
      return { not: value("NOT", a, b), and: value("AND", a, b), or: value("OR", a, b), nand: value("NAND", a, b),
        nor: value("NOR", a, b), xor: value("XOR", a, b), say: say };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      CELLS.forEach(function (cell) {
        var kind = cell[0], x = cell[1] - 22, y = cell[2], g = gate(kind, x, y), xl = x - 30;
        var ins = kind === "NOT" ? [[v.a, y, "A"]] : [[v.a, y - S / 4, "A"], [v.b, y + S / 4, "B"]];
        ins.forEach(function (p) {
          out.push(wire(p[0], xl, p[1], g.back(p[1]), p[1]));
          out.push(tx("num", xl - 4, p[1] + 3.5, String(p[0]), "end"));
        });
        var y1 = value(kind, v.a, v.b);
        out.push(wire(y1, g.xo, y, g.xo + 20, y));
        out.push(g.svg);
        out.push(tx(y1 ? "lab a" : "lab", g.xo + 24, y + 4, String(y1), "start"));
        out.push(tx("lab", cell[1], y + S / 2 + 18, kind));
      });
      return out.join("");
    },
  };
})());
