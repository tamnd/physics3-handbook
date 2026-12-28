---
title: Giới hạn của một tranzito
source: content/E2-electronics/04-transistors/06-trn-limits.md
source_hash: "366675a3"
translator: agent
reviewed_by: ""
---

Mô hình trên @fig:trn-model là một đường thẳng vẽ trên một hàm mũ. Nó tốt với tín hiệu nhỏ, và hệ số khuếch đại @eq:trn-gain suy ra từ nó. Tín hiệu thật không phải lúc nào cũng nhỏ, và một tầng thật gặp ba giới hạn. Hàm mũ làm méo dạng một tín hiệu lớn. Nguồn và vùng bão hoà xén mất phần dao động. Điện dung của tranzito, nhân lên theo hệ số khuếch đại, lấy mất các tần số cao. Mục này gán con số cho từng giới hạn với bộ khuếch đại trên @fig:trn-amp. Cả ba cùng giải thích vì sao một bộ khuếch đại tốt cần nhiều hơn một tranzito.

## Hàm mũ làm méo tín hiệu

Đặt một hiệu điện thế hình sin $v_\mathrm{be} = V\cos\omega t$ lên cực gốc của tầng, với cực phát được nối thoát. Đặt $x = V/V_\mathrm{T}$, dòng điện cực góp là
$$ I_\mathrm{C}\,\mathrm{e}^{x\cos\omega t} = I_\mathrm{C}\left(1 + x\cos\omega t + \frac{x^2}{2}\cos^2\omega t + \dots\right) . $$
Vì $\cos^2\omega t = \tfrac12(1 + \cos 2\omega t)$, số hạng thứ ba chứa một thành phần ở tần số gấp đôi, có biên độ $I_\mathrm{C}x^2/4$. So với thành phần $I_\mathrm{C}x$ ở tần số của tín hiệu, hoạ âm bậc hai có độ lớn tương đối
$$ \mathrm{HD}_2 \approx \frac{x}{4} = \frac{V}{4V_\mathrm{T}} . $$ {#eq:trn-hd2}

::: definition def:trn-distortion (Méo hài)
**Méo hài** là sự biến dạng của một hình sin do một linh kiện không tuyến tính, thể hiện qua các hoạ âm của tín hiệu vốn không có ở đầu vào. *Độ méo hoạ âm bậc hai* $\mathrm{HD}_2$ là biên độ của hoạ âm ở tần số gấp đôi chia cho biên độ ở tần số của tín hiệu.
:::

Muốn độ méo bằng 1 % thì cần $V = 4 \times 0{,}01 \times \qty{25.7}{mV} = \qty{1.0}{mV}$. Với hệ số khuếch đại 155, đầu ra khi đó chỉ là $\qty{0.16}{V}$. Với $\qty{10}{mV}$ ở đầu vào, @eq:trn-hd2 cho gần 10 %. Dòng điện khi ấy tăng 48 % ở nửa chu kì này và chỉ giảm 32 % ở nửa chu kì kia, như trên @fig:trn-distortion(a). Tai người nghe ra độ méo vài phần trăm trong một âm thuần, và một bộ khuếch đại tốt giữ độ méo ở mức thấp hơn 0,1 % rất nhiều.

::: figure fig:trn-distortion {fig=e2-04-distortion width=1}
Độ méo của tầng trên @fig:trn-amp, do định luật hàm mũ @eq:trn-ic. (a) Dòng điện cực góp với một hình sin $\qty{10}{mV}$ ở cực gốc khi cực phát được nối thoát (nét liền), so với một hình sin có cùng biên độ (nét đứt). Dòng điện tăng 48 % và giảm 32 %. (b) Độ méo hoạ âm bậc hai theo biên độ của đầu ra, khi cực phát được nối thoát (hệ số khuếch đại 155) và khi có $\qty{100}{Ω}$ hồi tiếp âm ở cực phát (hệ số khuếch đại 37). Ở cùng một đầu ra, hồi tiếp âm làm độ méo giảm khoảng năm lần.
:::

Hồi tiếp âm ở cực phát cũng giúp ở đây. Khi $R_\mathrm{E}$ không được nối thoát, lớp chuyển tiếp chỉ thấy một phần của tín hiệu vào, $v_\mathrm{be} = v_\mathrm{in}/(1 + g_\mathrm{m}R_\mathrm{E})$. Phần còn lại nằm trên $R_\mathrm{E}$, là một linh kiện tuyến tính. Điện trở cực phát còn đóng vai một vòng hồi tiếp sửa lại chỗ uốn của hàm mũ. Ở cùng một đầu ra, hoạ âm bậc hai giảm khoảng $1 + g_\mathrm{m}R_\mathrm{E}$ lần. Với $\qty{100}{Ω}$ không nối thoát ở $\qty{0.95}{mA}$, thừa số ấy bằng $1 + \qty{36.9}{mS} \times \qty{100}{Ω} = 4{,}7$. @fig:trn-distortion(b) cho thấy hệ số khuếch đại được đổi lấy độ tuyến tính: một đầu ra $\qty{1}{V}$ có độ méo 6,2 % khi khuếch đại tối đa và 1,3 % khi có hồi tiếp âm.

## Phần dao động bị xén

Đầu ra có thể lớn tới đâu? Hiệu điện thế không đổi của cực góp trên @fig:trn-amp là $\qty{4.9}{V}$, và tín hiệu dao động quanh mức đó. Đi xuống, cực góp không thể vượt qua mép vùng bão hoà, cao hơn cực phát ở $\qty{0.9}{V}$ khoảng $\qty{0.2}{V}$. Như vậy còn $\qty{3.8}{V}$. Đi lên, dòng điện không thể giảm dưới không. Khi không có tải, điều đó cho phép cực góp lên tới nguồn, cao hơn $\qty{4.1}{V}$. Với một tải $\qty{10}{kΩ}$ nối qua tụ ra, dòng điện của tải cũng lấy từ tranzito. Khi đó cực góp chỉ lên được $I_\mathrm{C}(R_\mathrm{C} \parallel R_\mathrm{L}) = \qty{0.88}{mA} \times \qty{3.2}{kΩ} = \qty{2.8}{V}$. Vượt quá các giới hạn này, đầu ra bị xén phẳng, như ở mức toàn thang của card âm thanh trong @sec:sig-sound-card. Khi khuếch đại tối đa, tầng đã méo nặng từ lâu trước khi bị xén. Khi có hồi tiếp âm, nó có thể bị xén trước.

## Điện dung bị nhân theo hệ số khuếch đại

Bên trong tranzito, hai lớp chuyển tiếp có điện dung vài picôfara. Bảng thông số của 2N3904 cho nhiều nhất $\qty{4}{pF}$ giữa cực góp và cực gốc [@onsemi2021bjt]. Tụ điện nhỏ ấy nối đầu ra với đầu vào, mà đầu ra lại chuyển động ngược chiều, lớn gấp 155 lần. Một thay đổi $v$ ở cực gốc đặt $v(1 + 155)$ lên tụ điện. Vì thế nó lấy dòng điện như một tụ $156 \times \qty{4}{pF} = \qty{620}{pF}$ nối xuống đất. Sự nhân điện dung theo hệ số khuếch đại này gọi là *hiệu ứng Miller*.

::: example ex:trn-miller (Tần số gãy trên của bộ khuếch đại)
*Bài toán.* Một micrô có điện trở Thévenin $\qty{2.0}{kΩ}$ cấp tín hiệu cho bộ khuếch đại trên @fig:trn-amp. Ước tính tần số gãy trên do hiệu ứng Miller quyết định.

*Lời giải.* Nhìn từ tụ điện, nguồn và điện trở vào $\qty{2.9}{kΩ}$ mắc song song: $\qty{2.0}{kΩ} \parallel \qty{2.9}{kΩ} = \qty{1.2}{kΩ}$. Bộ lọc thông thấp gồm $\qty{1.2}{kΩ}$ và $\qty{620}{pF}$ có tần số gãy $1/(2\pi \times \qty{1.2}{kΩ} \times \qty{620}{pF}) = \qty{0.21}{MHz}$.

*Kiểm tra.* Điện dung giữa cực gốc và cực phát cộng thêm vào $\qty{620}{pF}$, và tần số gãy còn thấp hơn nữa. Nó vẫn cao hơn $\qty{20}{kHz}$ rất nhiều, nên hiệu ứng Miller không giới hạn một bộ khuếch đại âm thanh có hệ số khuếch đại này. Với một nguồn $\qty{100}{kΩ}$, như bộ thu âm của đàn ghi-ta, tần số gãy sẽ giảm xuống $\qty{90}{kHz}$, và với hệ số khuếch đại lớn hơn thì giảm theo tỉ lệ.
:::

## Điều một tranzito không làm được

Cả ba giới hạn đều đến từ tranzito, và đều phụ thuộc vào $g_\mathrm{m}$, tức là vào dòng điện. Hồi tiếp âm ở cực phát, cách chữa đầu tiên, bỏ bớt hệ số khuếch đại để lấy độ tuyến tính và độ ổn định. Các bộ khuếch đại tốt hơn dùng nhiều tranzito: một tranzito để khuếch đại, những tranzito khác để nâng điện trở vào, hạ điện trở ra và giữ phân cực. Rồi chúng lấy một hệ số khuếch đại lớn và đổi lại phần lớn hệ số ấy qua hồi tiếp. Kết quả là bộ khuếch đại thuật toán của Chương 5. Hệ số khuếch đại của nó do hai điện trở quyết định, như trong @eq:trn-degen, nhưng độ méo nhỏ hơn rất nhiều.

::: check chk:trn-limits
1. Ở biên độ vào bằng bao nhiêu thì tầng có nối thoát đạt 5 % hoạ âm bậc hai? Khi đó đầu ra bằng bao nhiêu?
2. Đầu ra trên @fig:trn-distortion(a) bị kéo dãn theo chiều nào, lên hay xuống? Dòng điện cực góp tăng nhiều hơn giảm.
3. Vì sao một tầng có hệ số khuếch đại 10 chịu hiệu ứng Miller ít hơn nhiều so với một tầng có hệ số khuếch đại 155?
:::
