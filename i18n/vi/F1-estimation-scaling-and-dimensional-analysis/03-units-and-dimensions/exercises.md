---
title: "Bài tập"
source: content/F1-estimation-scaling-and-dimensional-analysis/03-units-and-dimensions/exercises.md
source_hash: "f5b76af2"
translator: agent:f1
reviewed_by: ""
---

## Đơn vị

::: exercise exr:dim-convert {level=1 kind=computation}
Hãy đổi đơn vị bằng các chuỗi phân số bằng 1. Dùng 1 dặm = 1609,344 m, 1 inch = 0,0254 m và 1 pound-lực = 4,448 N. (a) 100 km/h theo dặm mỗi giờ. (b) Áp suất của không khí ở mực nước biển, 101 325 Pa, theo pound-lực trên inch vuông. (c) Khối lượng riêng của nước, 1000 kg/m³, theo g/cm³.
:::

::: exercise exr:dim-cs-metre {level=2 kind=computation}
SI định nghĩa giây bằng tần số $\Delta\nu_\mathrm{Cs}$ của xêsi và mét bằng $c$. (a) Hãy chứng tỏ rằng $c/\Delta\nu_\mathrm{Cs}$ là một độ dài. (b) Hãy tìm độ dài này, bước sóng của bức xạ của xêsi. (c) Bao nhiêu bước sóng như vậy làm thành một mét?
:::

::: exercise exr:dim-impulse {level=1 kind=context}
Một chương trình ghi xung lượng của một lần đốt động cơ đẩy là 10,0, theo pound-lực giây. Một chương trình thứ hai đọc con số đó theo niutơn giây. (a) Hãy tìm xung lượng thật theo niutơn giây. (b) Xung lượng mà chương trình thứ hai dùng nhỏ đi bao nhiêu lần? (c) Chương trình thứ nhất nên ghi gì kèm theo mỗi con số để chương trình thứ hai có thể kiểm tra nó?
:::

## Thứ nguyên

::: exercise exr:dim-columns {level=1 kind=computation}
@fig:dim-exr-columns vẽ các cột của bốn đại lượng, từ A đến D, dưới dạng số mũ của $\mathsf{L}$, $\mathsf{M}$ và $\mathsf{T}$. (a) Hãy viết thứ nguyên của mỗi đại lượng. (b) Hãy ghép chúng với một áp suất, một động lượng, một khối lượng riêng và một mômen động lượng $m v r$. (c) Đại lượng nào trong bốn đại lượng có thứ nguyên của một năng lượng nhân với một thời gian, thứ nguyên của hằng số Planck $h$?
:::

::: figure fig:dim-exr-columns {fig=f1-03-exr-columns width=0.8}
Các cột của bốn đại lượng A, B, C và D, dưới dạng số mũ của $\mathsf{L}$, $\mathsf{M}$ và $\mathsf{T}$, cho @exr:dim-columns. Một thanh hướng lên là một số mũ dương, và một thanh hướng xuống là một số mũ âm.
:::

::: exercise exr:dim-rc-time {level=2 kind=derivation}
Trong một mạch điện, hiệu điện thế giữa hai đầu một điện trở là $V = IR$, và điện tích trên một tụ điện là $Q = CV$, với $Q = It$ cho một dòng điện không đổi. Công suất là $P = VI$. (a) Hãy tìm thứ nguyên của $V$, $R$ và $C$ theo $\mathsf{L}$, $\mathsf{M}$, $\mathsf{T}$ và $\mathsf{I}$. (b) Hãy chứng tỏ rằng $RC$ là một thời gian. (c) Hãy tìm $RC$ với $R = 10$ kΩ và $C = 100$ µF.
:::

::: exercise exr:dim-kepler {level=2 kind=computation}
Định luật thứ ba của Kepler là $T^{2} = k a^{3}$, trong đó $T$ là chu kì của một hành tinh và $a$ là bán trục lớn của quỹ đạo của nó. (a) Hãy tìm thứ nguyên và đơn vị SI của $k$. (b) Lí thuyết của Newton cho $k = 4\pi^{2}/(G M_\odot)$, với $G M_\odot = 1.327 \times 10^{20}$ m³/s² cho Mặt Trời. Hãy chứng tỏ rằng biểu thức này đồng nhất, và tìm $k$ theo đơn vị SI. (c) Hãy viết $k$ theo năm bình phương trên đơn vị thiên văn lập phương, với 1 AU = $1.496 \times 10^{11}$ m và 1 năm = $3.156 \times 10^{7}$ s. Vì sao kết quả gần 1 đến vậy?
:::

## Tính đồng nhất và đại lượng không thứ nguyên

::: exercise exr:dim-find-error {level=1 kind=derivation}
Hãy kiểm tra tính đồng nhất của mỗi công thức, và nói công thức nào sai. (a) Động năng $E = \frac{1}{2} m v$. (b) Độ cao của một quả bóng ném lên với tốc độ $v$, $h = v^{2}/(2g)$. (c) Công suất của một lực $F$ tác dụng lên một vật có tốc độ $v$, $P = F v$. (d) Áp suất dưới nước ở độ sâu $h$, $p = \rho g h^{2}$, với $\rho$ là khối lượng riêng.
:::

::: exercise exr:dim-sin-degrees {level=2 kind=data}
@fig:dim-exr-sin-degrees vẽ $\sin\theta$ theo $\theta$ tính bằng độ, từ 0° đến 60°, cùng đường thẳng có độ dốc $\pi/180$ mỗi độ đi qua gốc tọa độ. (a) Hãy đọc khoảng cách giữa đường cong và đường thẳng ở 30° và ở 60°. (b) Hãy tính $\sin\theta$ và $\theta$ theo rađian ở 10° và ở 30°, và tìm sai số của $\sin\theta \approx \theta$ theo phần trăm. (c) Sai số dưới 1 % cho đến góc nào?
:::

::: figure fig:dim-exr-sin-degrees {fig=f1-03-exr-sin-degrees width=0.8}
Sin của một góc tính bằng độ, từ 0° đến 60°, và đường thẳng qua gốc tọa độ có độ dốc $\pi/180$ mỗi độ, cho @exr:dim-sin-degrees.
:::

## Quãng đường dừng xe

::: exercise exr:dim-kmh-rule {level=2 kind=computation}
Hãy viết quy tắc $d = v + v^{2}/20$ cho $d$ theo mét và $v$ theo km/h. (a) Hãy tìm hai hằng số cùng đơn vị của chúng, từ 0,682 s và 13,1 m/s² của @ex:dim-rule-constants, hoặc từ foot và dặm. (b) Hãy dùng quy tắc mới ở 80 km/h, và so sánh kết quả với hàng 50 mph trong bảng của @sec:dim-stopping-lab. Vì sao hai kết quả khác nhau một chút?
:::

::: exercise exr:dim-check-program {level=3 kind=computation}
Hãy viết một chương trình ngắn kiểm tra tính đồng nhất của một phương trình. (a) Lưu mỗi đại lượng dưới dạng cột số mũ của $\mathsf{L}$, $\mathsf{M}$ và $\mathsf{T}$. (b) Viết một hàm cho cột của một tích các lũy thừa của các đại lượng. (c) Đưa cho chương trình các số hạng của một phương trình, mỗi số hạng là một tích các lũy thừa, và in ra xem mọi số hạng có cùng một cột không. Hãy thử nó trên các phương trình của @exr:dim-find-error.
:::
