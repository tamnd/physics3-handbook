phbFigure("mom-collide", (function () {
  return {
    view: "0 0 560 300",
    model: function (v) { return { a: v.a }; },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="560" height="300"/>'];
      var C = ["soft", "fill-soft", "fill-a", "fill-ink", "body", "ground", "alt", "ref", "path", "line", "muted", "force", "vel", "dot", "dot-a", "axis", "grid", "accent", "fill-a head", "vel head", "force head", "fill-ink head", "body head", "hi", "pos", "neg", "fill-alt", "fill-muted"];
      C.forEach(function (c, i) {
        var x = 10 + (i % 7) * 78, y = 10 + Math.floor(i / 7) * 60;
        out.push('<rect class="' + c + '" x="' + x + '" y="' + y + '" width="30" height="22"/>');
        out.push('<line class="' + c + '" x1="' + (x + 36) + '" y1="' + (y + 5) + '" x2="' + (x + 70) + '" y2="' + (y + 20) + '"/>');
        out.push('<text class="num" x="' + x + '" y="' + (y + 36) + '">' + c + '</text>');
      });
      ["lab", "num", "lab a", "num a", "vel", "force", "lab vel", "lab b", "num b"].forEach(function (c, i) {
        out.push('<text class="' + c + '" x="' + (10 + i * 60) + '" y="270">' + c + ' 1,5</text>');
      });
      return out.join("");
    }
  };
})());
