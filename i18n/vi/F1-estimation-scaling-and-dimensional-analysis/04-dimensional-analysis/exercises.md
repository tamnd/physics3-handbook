---
title: "Bài tập"
source: content/F1-estimation-scaling-and-dimensional-analysis/04-dimensional-analysis/exercises.md
source_hash: "7e3d181c"
translator: agent:f1
reviewed_by: ""
---

## Phương pháp Rayleigh

::: exercise exr:dan-spring {level=1 kind=derivation}
Một vật có khối lượng $m$ treo vào một lò xo có độ cứng $k$, một lực trên một độ dài, và dao động lên xuống. (a) Hãy tìm dạng của chu kì $T$ từ $m$ và $k$. (b) Chu kì thay đổi bao nhiêu lần khi khối lượng tăng lên 4 lần? (c) Hãy đưa cả $g$ vào danh sách, và chứng tỏ rằng số mũ của nó bằng không.
:::

::: exercise exr:dan-helium {level=2 kind=computation}
Heli ở 20 °C và ở $p = \const{atm}$ có khối lượng riêng $\qty{0.1664}{kg/m^3}$, và tỉ số các nhiệt dung của nó là $\gamma = 5/3$. (a) Hãy tìm tốc độ âm trong heli với hằng số 1 của Newton. (b) Hãy tìm nó với hằng số $\sqrt{\gamma}$ của Laplace. (c) Hãy tìm tỉ số của tốc độ trong heli và tốc độ trong không khí, 343,4 m/s. Giọng nói nghe cao hơn sau khi hít một hơi heli. Tại sao?
:::

::: exercise exr:dan-drop {level=2 kind=derivation}
Một giọt nước nhỏ dao động quanh hình tròn của nó (@fig:dan-exr-drop). Sức căng bề mặt kéo nó trở lại, và quán tính của nước mang nó vượt qua hình tròn. (a) Hãy tìm dạng của tần số $\nu$ của dao động từ $\gamma_\mathrm{s}$, $\rho$ và bán kính $R$. (b) Hãy tìm $\sqrt{\gamma_\mathrm{s}/(\rho R^{3})}$ với $R = 1$ mm, với $\gamma_\mathrm{s}$ và $\rho$ của @sec:dan-waves. (c) Tần số thay đổi bao nhiêu lần với một giọt có bán kính 2 mm?
:::

::: figure fig:dan-exr-drop {fig=f1-04-exr-drop width=0.8}
Một giọt nước bán kính $R$ dao động, cho @exr:dan-drop. Nó chuyển từ một hình dài sang một hình tròn rồi sang một hình dẹt, và quay trở lại. Sức căng bề mặt kéo nó về phía hình tròn.
:::

::: exercise exr:dan-drag-ratios {level=1 kind=computation}
Hãy dùng định luật lực cản $F = C\rho v^{2} A$ của @sec:dan-rayleigh, với một giá trị của $C$ trong mỗi phần. (a) Một người đi xe đạp đi với tốc độ gấp đôi. Lực cản và công suất $F v$ chống lại lực cản thay đổi bao nhiêu lần? (b) Hãy tìm tỉ số của lực cản lên một ô tô ở 120 km/h và lực cản ở 90 km/h. (c) Một quả bóng chuyển động trong nước, $\rho = \qty{998}{kg/m^3}$, và trong không khí, $\rho = \qty{1.204}{kg/m^3}$, với cùng một tốc độ. Hãy tìm tỉ số của hai lực cản.
:::

## Quỹ đạo

::: exercise exr:dan-saturn {level=2 kind=data}
Trong `nasa-planets`, Titan quay quanh Sao Thổ ở $a = \qty{1221870}{km}$ trong 15,945421 ngày [@williams2025saturnian]. (a) Hãy dùng @eq:dan-kepler với $C = 2\pi$ và $G = \const{G}$ để tìm khối lượng của Sao Thổ. (b) Hãy so sánh nó với khối lượng trong bảng, $\qty{5.68e26}{kg}$ [@williams2026]. (c) Tại sao khối lượng của Titan không thay đổi đáp số nhiều?
:::

::: exercise exr:dan-geostationary {level=1 kind=computation}
Một vệ tinh địa tĩnh quay quanh Trái Đất một vòng trong 0,99727 ngày, thời gian của một vòng quay của Trái Đất, nên nó ở yên phía trên một điểm của xích đạo. (a) Hãy dùng Mặt Trăng, 27,3 ngày ở $a = \qty{384000}{km}$, để tìm bán kính quỹ đạo của vệ tinh mà không cần hằng số. (b) Hãy tìm độ cao của vệ tinh so với mặt đất, với bán kính của Trái Đất là 6378 km. (c) Bán kính tính từ tích $GM$ của Trái Đất là 42 164 km. Hãy nêu hai lí do vì sao đáp số của bạn khác đi một chút.
:::

## Sóng

::: exercise exr:dan-tsunami {level=2 kind=context}
Một sóng thần có bước sóng hơn 100 km, dài hơn nhiều so với độ sâu $h$ của đại dương. Khi đó độ sâu quyết định tốc độ thay cho bước sóng. (a) Hãy tìm dạng của tốc độ từ $g$, $h$ và $\rho$. (b) Lí thuyết đầy đủ cho $C = 1$. Hãy tìm tốc độ với $h = 4000$ m, theo m/s và theo km/h. (c) Hãy tìm thời gian sóng thần cần để đi qua 10 000 km đại dương có độ sâu này.
:::

::: exercise exr:dan-guitar {level=2 kind=derivation}
Một sợi dây có độ dài $L_\text{s}$ được giữ cố định ở hai đầu. (a) Hãy tìm dạng của tần số $\nu$ của nốt nhạc của nó từ $L_\text{s}$, $F$ và $\mu$. (b) Lí thuyết đầy đủ cho $C = \frac{1}{2}$ với nốt thấp nhất. Hãy tìm $\nu$ cho sợi dây của @ex:dan-string với $L_\text{s} = \qty{0.648}{m}$. (c) Lực căng phải thay đổi bao nhiêu lần để nâng nốt nhạc lên một quãng tám, tức tần số gấp đôi?
:::

## Bài thực hành

::: exercise exr:dan-spring-data {level=2 kind=data}
@fig:dan-exr-spring cho các chu kì của một vật treo vào lò xo với năm khối lượng, trên các trục log-log, cùng với đường khớp. Các số đo là mô phỏng. Với 0,05 kg, 0,10 kg, 0,20 kg, 0,30 kg và 0,50 kg, các chu kì là 0,313 s, 0,446 s, 0,634 s, 0,781 s và 0,983 s. (a) Hãy tìm độ dốc từ điểm đầu và điểm cuối. (b) Phép khớp cho độ dốc $0.500 \pm 0.006$. Hãy so sánh nó với số mũ của @exr:dan-spring. (c) Đường khớp cho $T = 1.409$ s tại $m = 1$ kg. Hãy tìm $k$ với $C = 2\pi$.
:::

::: figure fig:dan-exr-spring {fig=f1-04-exr-spring width=0.8}
Các chu kì của một vật treo vào lò xo theo khối lượng của nó, trên các trục log-log, cùng với đường khớp, cho @exr:dan-spring-data. Các số đo là mô phỏng.
:::

## Các giới hạn

::: exercise exr:dan-viscous-drag {level=3 kind=derivation}
Hãy đưa độ nhớt $\eta$ của không khí vào danh sách của định luật lực cản, cùng với $\rho$, $v$ và đường kính $D$ của quả bóng, trong đó $\dim\eta = \mathsf{M}\mathsf{L}^{-1}\mathsf{T}^{-1}$. (a) Hãy viết ba phương trình cho các số mũ của $F = C\rho^{x} v^{y} D^{z} \eta^{w}$. (b) Hãy chứng tỏ rằng một số mũ vẫn tự do, và viết nghiệm với $w$ tự do. (c) Hãy chứng tỏ rằng định luật có dạng $F = \rho v^{2} D^{2}\, \phi(\rho v D/\eta)$, trong đó $\phi$ là một hàm mà phương pháp không thể cho ta.
:::
