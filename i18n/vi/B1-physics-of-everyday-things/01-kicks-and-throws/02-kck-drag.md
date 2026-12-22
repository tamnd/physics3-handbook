---
title: Lực cản lên một quả bóng
source: content/B1-physics-of-everyday-things/01-kicks-and-throws/02-kck-drag.md
source_hash: "d4df1e4c"
translator: agent
reviewed_by: ""
---

@sec:kck-flight-without-air cho thấy không khí lấy đi hơn một phần ba tầm xa của một cú sút. Trong mục này chúng ta xem xét lực cản kĩ hơn. Chúng ta tìm quãng đường mà trên đó không khí làm chậm một quả bóng, và thấy vì sao hệ số cản của một quả bóng không phải là một số cố định.

## Độ dài cản

Xét một quả bóng chuyển động trên một đường gần như nằm ngang, đủ nhanh để lực cản là lực chính dọc theo đường đi. Trọng lực vuông góc với một đường nằm ngang, nên lúc đầu nó không thay đổi tốc độ. Chỉ có lực cản thay đổi tốc độ.

::: derivation der:kck-drag-length (Tốc độ giảm theo hàm mũ với quãng đường)
Gọi $x$ là quãng đường dọc theo đường đi và $v$ là tốc độ. Với lực cản bậc hai và một $C_\mathrm{D}$ không đổi, định luật thứ hai của Newton dọc theo đường đi là
$$ m\frac{\mathrm{d}v}{\mathrm{d}t} = -\tfrac12 \rho C_\mathrm{D} A v^2 . $$
Quả bóng đi được $\mathrm{d}x = v\,\mathrm{d}t$, nên $\mathrm{d}v/\mathrm{d}t = v\,\mathrm{d}v/\mathrm{d}x$. Chia hai vế cho $mv$:
$$ \frac{\mathrm{d}v}{\mathrm{d}x} = -\frac{v}{L_\mathrm{D}}, \qquad L_\mathrm{D} = \frac{2m}{\rho C_\mathrm{D} A} . $$ {#eq:kck-drag-length}
Đây là một phương trình tách biến được với một $L_\mathrm{D}$ không đổi. Với $v = v_0$ tại $x = 0$, nghiệm của nó là
$$ v = v_0\, e^{-x/L_\mathrm{D}} . $$ {#eq:kck-speed-decay}
:::

Độ dài $L_\mathrm{D}$ là **độ dài cản** của quả bóng. Trên một độ dài cản, tốc độ giảm đi $e$ lần, còn 37 phần trăm giá trị ban đầu. Tốc độ giảm theo quãng đường, không theo thời gian, và trên mỗi đoạn đường bằng nhau nó giảm cùng một tỉ lệ. Kết quả đúng trên một đường nằm ngang với một $C_\mathrm{D}$ không đổi; một đường đi lên hoặc đi xuống còn mất hoặc được tốc độ do trọng lực.

Độ dài cản liên hệ với tốc độ giới hạn. Từ @eq:terminal-speed, $v_t^2 = 2mg/(\rho C_\mathrm{D} A) = g L_\mathrm{D}$, nên
$$ L_\mathrm{D} = \frac{v_t^2}{g} . $$ {#eq:kck-drag-length-vt}
Một quả bóng có tốc độ giới hạn cao cũng có độ dài cản lớn. Độ dài cản là con số tốt hơn cho một cú sút thẳng hoặc một cú đập, khi quả bóng chuyển động nhanh dọc theo một đường gần như thẳng.

::: example ex:kck-drag-lengths (Độ dài cản của một quả bóng đá và một quả tạ)
Tìm độ dài cản của một quả bóng đá được sút và của một quả tạ, với các giá trị của bảng trong @sec:kck-flight-without-air. Sau $\qty{25}{m}$, quả bóng đá còn giữ bao nhiêu tốc độ?

Quả bóng đá có $m = \qty{0.43}{kg}$, $A = \qty{0.0380}{m^2}$ và $C_\mathrm{D} = 0{,}25$:
$$ L_\mathrm{D} = \frac{2 \times \qty{0.43}{kg}}{\qty{1.2}{kg/m^3} \times 0.25 \times \qty{0.0380}{m^2}} = \qty{75.4}{m} . $$
Quả tạ có $m = \qty{7.26}{kg}$, $A = \pi (\qty{0.12}{m})^2/4 = \qty{0.0113}{m^2}$ và $C_\mathrm{D} = 0{,}5$, nên $L_\mathrm{D} = \qty{2140}{m}$. Độ dài cản của quả tạ gấp 28 lần của quả bóng đá. Một cú ném $\qty{20}{m}$ nhỏ hơn 1 phần trăm của độ dài đó, và quả tạ giữ 99 phần trăm tốc độ của nó.

Sau $\qty{25}{m}$, quả bóng đá giữ phần $e^{-25/75{,}4} = 0{,}718$ tốc độ của nó. Một cú sút ở $\qty{25}{m/s}$ tới khung thành với khoảng $\qty{17.9}{m/s}$.
:::

@fig:kck-speed-decay cho thấy @eq:kck-speed-decay với bốn quả bóng. Quả bóng bàn có $L_\mathrm{D} = \qty{7.16}{m}$. Trên chiều dài của bàn, $\qty{2.74}{m}$ [@ittf2022], nó chỉ giữ 68 phần trăm tốc độ của nó. Quả bóng bãi biển, với $L_\mathrm{D} = \qty{2.65}{m}$, mất phần lớn tốc độ của nó trong vài mét.

::: figure fig:kck-speed-decay {fig=b1-01-speed-decay width=0.9}
Tốc độ của bốn quả bóng trên một đường nằm ngang, tính theo phần của tốc độ ban đầu, theo quãng đường, từ @eq:kck-speed-decay. Các độ dài cản là $\qty{2140}{m}$ cho quả tạ, $\qty{75.4}{m}$ cho quả bóng đá, $\qty{7.16}{m}$ cho quả bóng bàn và $\qty{2.65}{m}$ cho quả bóng bãi biển. Đường nét đứt là mức $1/e$, mà mỗi quả bóng đạt tới ở một độ dài cản.
:::

## Số Reynolds

Hệ số cản phụ thuộc vào cách không khí chảy quanh quả bóng. Một con số duy nhất quyết định kiểu dòng chảy: số Reynolds của M1,
$$ \mathrm{Re} = \frac{\rho v d}{\eta} , $$ {#eq:kck-reynolds}
trong đó $\eta$ là độ nhớt của không khí, khoảng $\qty{1.8e-5}{Pa.s}$ gần $\qty{20}{°C}$. Con số này không có đơn vị. Nó so sánh quán tính của phần không khí mà quả bóng đẩy sang bên với ma sát bên trong không khí. Hai quả bóng khác kích thước ở các tốc độ khác nhau có cùng một hình dạng dòng chảy, và cùng $C_\mathrm{D}$, khi chúng có cùng $\mathrm{Re}$, cùng bề mặt và không xoáy.

::: example ex:kck-reynolds (Số Reynolds của một quả bóng đá và một quả bóng bàn)
Với một quả bóng đá có $d = \qty{0.22}{m}$ ở $\qty{25}{m/s}$,
$$ \mathrm{Re} = \frac{\qty{1.2}{kg/m^3} \times \qty{25}{m/s} \times \qty{0.22}{m}}{\qty{1.8e-5}{Pa.s}} = \qty{3.67e5}{} . $$
Với một quả bóng bàn có $d = \qty{0.040}{m}$ ở $\qty{10}{m/s}$, $\mathrm{Re} = \qty{2.67e4}{}$. Quả bóng đá lớn hơn 5,5 lần và nhanh hơn 2,5 lần, nên số Reynolds của nó lớn hơn 14 lần.
:::

## Khủng hoảng lực cản

@fig:kck-drag-crisis cho thấy hệ số cản của một quả cầu nhẵn theo số Reynolds. Đường cong là đường khớp của Morrison với dữ liệu ống khí động cho các quả cầu [@morrison2016]. Từ $\mathrm{Re} = 10^3$ đến khoảng $2 \times 10^5$, hệ số thay đổi ít, từ khoảng 0,4 đến 0,5. Đây là khoảng mà định luật lực cản bậc hai của M1 đúng với một $C_\mathrm{D}$. Sau đó, giữa khoảng $2 \times 10^5$ và $4 \times 10^5$, hệ số giảm xuống khoảng một phần tư giá trị của nó. Ở một tốc độ cao hơn, quả bóng chịu lực cản nhỏ hơn ở một tốc độ thấp hơn. Sự giảm đột ngột này là **khủng hoảng lực cản**.

::: figure fig:kck-drag-crisis {fig=b1-01-drag-crisis width=1 interactive=kck-drag-crisis}
Hệ số cản của một quả cầu nhẵn theo số Reynolds trên một trục logarit, từ đường khớp của Morrison với dữ liệu ống khí động. Hệ số giảm mạnh gần $\mathrm{Re} = 3 \times 10^5$, đó là khủng hoảng lực cản. Dải tô màu là khoảng của số Reynolds tới hạn của các quả bóng đá, từ $\qty{2.2e5}{}$ đến $\qty{3.0e5}{}$, do Asai và các đồng nghiệp đo. Các dấu trên trục là bốn quả bóng của @sec:kck-flight-without-air ở các tốc độ của môn chơi của chúng. Trong hình động, một thanh trượt đặt tốc độ của một quả bóng đá, và điểm trên đường cong cùng vùng xoáy phía sau quả bóng thay đổi.
:::

Nguyên nhân nằm ở lớp không khí mỏng sát bề mặt quả bóng, lớp biên. @fig:kck-wakes vẽ hai trường hợp. Ở các tốc độ thấp hơn, lớp biên là chảy tầng: không khí trong nó trượt thành các lớp trơn. Một lớp chảy tầng có ít động lượng gần thành, và nó rời bề mặt sớm, gần chỗ rộng nhất của quả bóng. Phía sau quả bóng hình thành một vùng xoáy rộng gồm không khí chậm và cuộn xoáy, và áp suất ở đó vẫn thấp. Phía trước quả bóng có áp suất cao và phía sau có áp suất thấp, và hiệu này là phần lớn lực cản.

Ở một số Reynolds cao hơn, lớp biên trở thành chảy rối trước khi nó rời bề mặt. Các xoáy của nó mang không khí nhanh từ bên ngoài xuống tới thành, nên lớp bám trên quả bóng lâu hơn. Nó rời bề mặt xa hơn về phía sau, và vùng xoáy hẹp hơn. Áp suất phía sau quả bóng hồi phục một phần, và lực cản giảm. Với một quả cầu nhẵn, qua khủng hoảng, điểm tách dời từ khoảng $\qty{75}{°}$ tính từ điểm trước tới khoảng $\qty{135}{°}$ [@asai2007].

::: figure fig:kck-wakes {fig=b1-01-wakes width=1}
Dòng chảy qua một quả bóng, được vẽ, không phải tính toán. (a) Dưới khủng hoảng lực cản, lớp biên chảy tầng rời bề mặt gần $\qty{75}{°}$ tính từ phía trước, và vùng xoáy rộng. (b) Trên khủng hoảng, lớp biên chảy rối rời bề mặt gần $\qty{135}{°}$, và vùng xoáy hẹp hơn. Các chấm đánh dấu các điểm nơi dòng chảy rời bề mặt.
:::

Với một quả bóng đá, khủng hoảng đến sớm hơn. Asai và các đồng nghiệp đã đo các quả bóng đá trong một ống khí động [@asai2007]. Khi không xoáy, $C_\mathrm{D}$ khoảng 0,43 dưới khủng hoảng và khoảng 0,15 trên khủng hoảng. Số Reynolds tới hạn nằm giữa $\qty{2.2e5}{}$ và $\qty{3.0e5}{}$, thấp hơn khoảng $\qty{3.5e5}{}$ đến $\qty{4.0e5}{}$ mà họ đưa ra cho các quả cầu nhẵn. Với các giá trị $\rho$ và $\eta$ của chúng ta, đây là một tốc độ từ $\qty{15.0}{m/s}$ đến $\qty{20.5}{m/s}$ cho một quả bóng $\qty{0.22}{m}$. Với một quả bóng xoáy ở các tốc độ từ 22 đến 30 m/s, với tham số quay của @sec:kck-magnus gần 0,18, họ ước tính $C_\mathrm{D}$ gần 0,25. Đây là giá trị mô hình mà chúng ta dùng cho một quả bóng đá được sút.

Một cú sút mạnh hoặc một cú sút phạt rời chân ở khoảng 25 đến 35 m/s, trên khủng hoảng. Asai và các đồng nghiệp cho rằng quả bóng tới khung thành trước khi nó chậm lại vào khủng hoảng [@asai2007]. Theo @eq:kck-speed-decay, trên $\qty{25}{m}$ một quả bóng đá chậm đi 28 phần trăm. Một cú sút ở $\qty{35}{m/s}$ vẫn còn $\qty{25.1}{m/s}$ ở khung thành. Một cú sút ở $\qty{25}{m/s}$ còn $\qty{17.9}{m/s}$, trong dải, gần cuối đường bay của nó. Một cú sút xa thì khác. Trên $\qty{40}{m}$, một quả bóng được sút ở $\qty{30}{m/s}$ chậm xuống khoảng $\qty{17.6}{m/s}$, theo @eq:kck-speed-decay, tức là trong dải. Khi đó hệ số cản của nó tăng gần cuối đường bay, và quả bóng chậm lại nhanh hơn. Một mô hình với một $C_\mathrm{D}$ bỏ sót điều này; một mô hình lấy $C_\mathrm{D}$ từ tốc độ ở mỗi bước có thể đưa nó vào.

## Vết lõm và đường may

Khủng hoảng lực cản đến khi lớp biên chuyển sang chảy rối. Một bề mặt nhám làm lớp biên chuyển sang chảy rối ở một tốc độ thấp hơn, nên nó dời khủng hoảng tới một số Reynolds thấp hơn. Các mảnh và các đường may của một quả bóng đá làm điều này, và đây là lí do khủng hoảng của nó đến trước khủng hoảng của một quả cầu nhẵn. Asai và các đồng nghiệp thấy quả bóng đá nằm giữa một quả cầu nhẵn và một quả bóng golf [@asai2007]. Các vết lõm của một quả bóng golf dời khủng hoảng xuống thấp hơn nữa.

Một cú phát bóng golf rời gậy ở khoảng $\qty{70}{m/s}$. Với một quả bóng $\qty{42.67}{mm}$, đây là $\mathrm{Re} = \qty{2.0e5}{}$, dưới khủng hoảng của một quả cầu nhẵn. Một quả bóng golf nhẵn sẽ bay trong khoảng lực cản cao. Các vết lõm đặt cú phát bóng lên trên khủng hoảng của quả bóng có vết lõm, trong khoảng lực cản thấp, và quả bóng đi xa hơn. Một bề mặt nhám có thêm lực cản ma sát, nhưng ở các tốc độ này ma sát là một phần nhỏ của lực cản. Vùng xoáy hẹp có ảnh hưởng lớn hơn.

::: check chk:kck-drag
1. Một quả bóng tennis có $m = \qty{0.057}{kg}$ và $d = \qty{0.066}{m}$. Với $C_\mathrm{D} = 0{,}5$, tìm độ dài cản của nó. Trên một sân dài $\qty{24}{m}$, một cú đánh thẳng giữ được phần nào tốc độ của nó?
2. Tìm số Reynolds của một quả bóng đá ở $\qty{10}{m/s}$. Nó ở trên hay dưới khủng hoảng?
3. Vì sao một bề mặt nhám làm giảm lực cản của một quả bóng ở một số tốc độ mà không ở các tốc độ khác?
:::
