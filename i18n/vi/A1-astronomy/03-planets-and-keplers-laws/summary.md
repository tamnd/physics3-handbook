---
title: Tóm tắt
source: content/A1-astronomy/03-planets-and-keplers-laws/summary.md
source_hash: "41ad3583"
translator: agent:m1ch08
reviewed_by: ""
---

- Những kẻ lang thang. Sao Thủy, Sao Kim, Sao Hỏa, Sao Mộc và Sao Thổ di chuyển giữa các sao ở gần hoàng đạo, vì quỹ đạo của chúng nằm gần như trong cùng một mặt phẳng. Sao Thủy và Sao Kim, các hành tinh trong, ở trong phạm vi $\qty{28}{°}$ và $\qty{47}{°}$ quanh Mặt Trời; các hành tinh ngoài có thể ở vị trí xung đối, đối diện với Mặt Trời (@sec:kep-wanderers).
- Các vị trí. Ly giác là góc tại Trái Đất giữa Mặt Trời và một hành tinh. Một hành tinh trong có một lần giao hội dưới, một lần giao hội trên và hai ly giác cực đại; một hành tinh ngoài có một lần giao hội, một lần xung đối và hai vị trí vuông góc, ở ly giác $\qty{90}{°}$ (@fig:kep-configurations).
- Các vòng nghịch hành. Một hành tinh ngoài đi về phía tây giữa các sao trong vài tuần quanh mỗi lần xung đối, một hành tinh trong quanh mỗi lần giao hội dưới, vì hành tinh bên trong nhanh hơn vượt qua hành tinh bên ngoài chậm hơn (@fig:kep-loop-geometry). Sao Hỏa đứng yên vào ngày 7 tháng 12 năm 2024 và ngày 24 tháng 2 năm 2025, và ở giữa hai ngày đó nó đi về phía tây $\qty{20.4}{°}$ theo xích kinh.
- Hai loại chu kì. Chu kì thiên văn là một vòng quanh Mặt Trời so với các sao, chu kì giao hội là thời gian giữa hai lần xung đối hoặc hai lần giao hội cùng loại: $1/T_\mathrm{syn} = 1/T_\mathrm{yr} - 1/T_\mathrm{sid}$ cho một hành tinh ngoài và $1/T_\mathrm{syn} = 1/T_\mathrm{sid} - 1/T_\mathrm{yr}$ cho một hành tinh trong (@der:kep-synodic). Trung bình Sao Hỏa trở lại xung đối sau 780 ngày, cho 687 ngày (@ex:kep-mars-period).
- Các hành tinh trong. Ở ly giác cực đại, đường ngắm tiếp xúc với quỹ đạo, nên $a = a_\oplus\sin\varepsilon_\mathrm{max}$ (@der:kep-inner-radius). Sao Kim ở $\qty{46}{°}$ cho $\qty{0.72}{au}$ (@ex:kep-venus-distance). Các ly giác cực đại của Sao Thủy chạy từ $\qty{17.9}{°}$ đến $\qty{27.8}{°}$, vì khoảng cách của nó đến Mặt Trời thay đổi.
- Các hành tinh ngoài. Từ lần xung đối đến vị trí vuông góc, Trái Đất vượt lên một góc $\theta = \qty{360}{°}\,\Delta t/T_\mathrm{syn}$, và $a = a_\oplus/\cos\theta$ (@der:kep-outer-radius). Sao Hỏa, 106 ngày, cho $\qty{1.52}{au}$ (@ex:kep-mars-distance); các chu kì riêng lẻ phân tán từ $\qty{1.35}{au}$ đến $\qty{2.13}{au}$, và với các hành tinh ở xa phương pháp này khuếch đại các sai số.
- Bảng của Copernicus. Từ các đường tròn của Ptolemy, Copernicus tìm được khoảng cách của các hành tinh theo đơn vị là quỹ đạo của Trái Đất, chính xác đến khoảng 1 phần trăm, và thấy rằng thứ tự theo khoảng cách là thứ tự theo chu kì (@sec:kep-copernicus-scale).

| Đại lượng | Kí hiệu | Công thức | Đơn vị |
| --- | --- | --- | --- |
| chu kì giao hội, hành tinh ngoài | $T_\mathrm{syn}$ | $1/T_\mathrm{syn} = 1/T_\mathrm{yr} - 1/T_\mathrm{sid}$ | $\mathrm{d}$ |
| chu kì giao hội, hành tinh trong | $T_\mathrm{syn}$ | $1/T_\mathrm{syn} = 1/T_\mathrm{sid} - 1/T_\mathrm{yr}$ | $\mathrm{d}$ |
| bán kính quỹ đạo, hành tinh trong | $a$ | $a_\oplus\sin\varepsilon_\mathrm{max}$ | $\mathrm{au}$ |
| góc vượt lên kể từ lần xung đối | $\theta$ | $\qty{360}{°}\,\Delta t/T_\mathrm{syn}$ | $\mathrm{°}$ |
| bán kính quỹ đạo, hành tinh ngoài | $a$ | $a_\oplus/\cos\theta$ | $\mathrm{au}$ |

## Kí hiệu

| Kí hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $T_\mathrm{sid}$ | chu kì thiên văn của một hành tinh | @sec:kep-wanderers |
| $T_\mathrm{syn}$ | chu kì giao hội của một hành tinh | @sec:kep-wanderers |
| $a$ | bán kính hoặc bán trục lớn của quỹ đạo một hành tinh | @sec:kep-copernicus-scale |
| $a_\oplus$ | bán kính quỹ đạo của Trái Đất | @sec:kep-copernicus-scale |
| $\varepsilon_\mathrm{max}$ | ly giác cực đại của một hành tinh trong | @sec:kep-copernicus-scale |
| $\Delta\lambda$ | hiệu các hoàng kinh của một hành tinh và Mặt Trời | @sec:kep-copernicus-scale |
| $\theta$ | góc tại Mặt Trời giữa Trái Đất và một hành tinh ngoài | @sec:kep-copernicus-scale |
| $\Delta t$ | thời gian từ lần xung đối đến vị trí vuông góc | @sec:kep-copernicus-scale |
