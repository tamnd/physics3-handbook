---
title: Điện tích được bảo toàn và có đơn vị nhỏ nhất
source: content/E1-electricity-and-magnetism/01-charge/02-chg-conservation.md
source_hash: "2c238ffa"
translator: agent
reviewed_by: ""
---

Cọ một quả bóng bay lên tóc, rồi đưa quả bóng lại gần tóc nhưng không chạm vào. Chúng hút nhau: tóc dựng lên về phía quả bóng. Vậy tóc cũng tích điện, với dấu ngược lại. Đặt quả bóng trở lại lên tóc và ấn xuống, lực hút gần như biến mất. Hai điện tích có độ lớn bằng nhau và trái dấu, và cộng lại chúng bằng không. Đó chính là điều mà sự bảo toàn điện tích tiên đoán.

## Sự bảo toàn

::: law law:chg-conservation (Bảo toàn điện tích) {lean="none: một định luật thực nghiệm; bằng chứng là các thí nghiệm của mục này"}
Trong một [hệ cô lập]{.idx}, tổng điện tích, tức là tổng của mọi điện tích dương và âm, không thay đổi. Điện tích có thể đi từ vật này sang vật khác, và một điện tích dương cùng một điện tích âm có thể cùng xuất hiện hoặc cùng biến mất, nhưng tổng vẫn giữ nguyên.
:::

Đây là **định luật bảo toàn điện tích**. Nó mạnh hơn phát biểu "cọ xát không tạo ra điện tích". Nó đúng trong mọi quá trình mà các nhà vật lí đã quan sát, kể cả trong các quá trình tạo ra và hủy các hạt. @fig:chg-pair-beta cho thấy hai quá trình như vậy.

::: figure fig:chg-pair-beta {fig=e1-01-pair-beta width=1 alt="Two panels. In the first, a photon with no track enters from the left and, near a nucleus, turns into two curved tracks that bend in opposite directions in a magnetic field: an electron with charge minus e and a positron with charge plus e. In the second, a neutron of charge zero turns into a proton of charge plus e, an electron of charge minus e and an antineutrino of charge zero. A sum below each panel gives zero before and zero after."}
Hai phép thử sự bảo toàn điện tích. (a) Một tia gamma không mang điện tạo ra một electron và một positron ở gần một hạt nhân. Trong từ trường, vết của chúng cong theo hai hướng ngược nhau, vì điện tích của chúng là $-e$ và $+e$. (b) Một neutron tự do phân rã thành một proton, một electron và một phản neutrino. Trong cả hai trường hợp, tổng điện tích bằng không trước và sau quá trình.
:::

Một tia gamma, tức là một photon không mang điện, có thể biến thành một electron và một positron. Electron có điện tích $-e$ và positron có điện tích $+e$, nên tổng bằng không cả trước và sau. Một neutron tự do, không mang điện, sống trung bình khoảng một phần tư giờ rồi phân rã thành một proton ($+e$), một electron ($-e$) và một phản neutrino (không mang điện). Tổng lại bằng không. Một quá trình vi phạm sự bảo toàn điện tích sẽ là, chẳng hạn, một electron phân rã thành các hạt không mang điện. [Máy dò Borexino]{.idx key="Borexino"} theo dõi các electron trong hàng tấn chất lỏng suốt nhiều năm và không thấy phân rã nào như vậy. Nếu electron phân rã thành một neutrino và một photon, thời gian sống trung bình của nó dài hơn $\qty{6.6e28}{yr}$ [@agostini2015], khoảng $5 \times 10^{18}$ lần tuổi của vũ trụ.

## Điện tích có đơn vị nhỏ nhất

Điện tích của electron có cùng độ lớn với điện tích của proton. Độ lớn này là **điện tích nguyên tố** $e$. Mọi hạt tự do mà các nhà vật lí đã tìm thấy đều có điện tích $0$, $+e$, $-e$ hoặc một số nguyên lần $e$. Vậy mọi điện tích $q$ của một vật là một số nguyên lần điện tích nguyên tố:

$$
q = N e, \qquad N = 0, \pm 1, \pm 2, \dots
$$ {#eq:chg-quantization}

Đây là **sự lượng tử hóa điện tích**. Từ năm 2019, SI cố định chính xác giá trị của $e$, $e = \const[full]{e}$, và định nghĩa culông từ giá trị đó. Khi đó một culông là điện tích của khoảng $6{,}24 \times 10^{18}$ proton.

[Quark]{.idx key="quark"}, thành phần của proton và neutron, có điện tích $\pm e/3$ và $\pm 2e/3$. Nhưng quark luôn liên kết thành nhóm có tổng điện tích là một bội số nguyên của $e$, và chưa thí nghiệm nào tìm thấy một quark tự do. Với một vật làm từ vật chất thông thường, @eq:chg-quantization nghiệm đúng.

Điện tích của proton và của electron bằng nhau đến mức nào? Nếu chúng khác nhau một phần nhỏ, một chất khí gồm các nguyên tử trung hòa sẽ mang điện, và chất khí sẽ tự đẩy mình giãn ra. Các thí nghiệm với chất khí trong một hộp cộng hưởng âm cho thấy tổng điện tích của proton và electron nhỏ hơn khoảng $10^{-21} e$ [@bressi2011]. Một chùm neutron chậm không bị lệch trong một điện trường mạnh, nên [điện tích của neutron]{.idx key="neutron!điện tích của"} cũng bằng không với độ chính xác khoảng $10^{-21} e$ [@baumann1988]. Vật chất thông thường trung hòa với độ chính xác đó, và điều này giải thích vì sao lực hấp dẫn, chứ không phải lực điện, chi phối chuyển động của các hành tinh (@sec:chg-coulomb-law).

::: example ex:chg-electrons-count (Các electron trên một quả bóng bay)
Một quả bóng bay nhận điện tích $q = -\qty{100}{nC}$ từ tóc của bạn. Có bao nhiêu electron đã di chuyển?

Theo @eq:chg-quantization, quả bóng có $N$ electron thừa, với $q = -N e$:

$$
N = \frac{|q|}{e} = \frac{\qty{1.00e-7}{C}}{\const[full]{e}} = 6.24 \times 10^{11}.
$$

Sáu trăm tỉ electron là một con số lớn, nhưng đó chỉ là một phần nhỏ của số electron trong quả bóng. Một quả bóng bay nặng vài gam có khoảng $10^{24}$ electron, nên chưa tới một electron trên $10^{12}$ đã di chuyển.
:::

::: estimate est:chg-water-charge (Điện tích trong một cốc nước)
Một cốc chứa $\qty{250}{g}$ nước. Các electron của nó mang bao nhiêu điện tích âm?

Một phân tử nước, H₂O, có $1 + 1 + 8 = 10$ electron. Khối lượng mol của nước là $\qty{18.0}{g/mol}$, nên cốc chứa $250 / 18{,}0 = 13{,}9$ mol, và có $\qty{13.9}{mol} \times 10 \times \const[full]{N_A} = 8{,}4 \times 10^{25}$ electron. Điện tích của chúng là

$$
Q = -(8.4 \times 10^{25}) \, e = -\qty{1.3e7}{C}.
$$

Các proton mang cùng điện tích đó với dấu cộng. Mười triệu culông nằm trong một cốc nước mà bạn không bao giờ nhận ra, vì hai loại triệt tiêu nhau. @est:chg-two-glasses tính lực trong trường hợp chúng không triệt tiêu nhau.
:::

## Các giọt dầu của Millikan

Làm sao chúng ta biết điện tích có đơn vị nhỏ nhất, và một đơn vị lớn bao nhiêu? Từ năm 1909 đến năm 1913, [Robert Millikan]{.idx key="Millikan, Robert"} đo điện tích của từng [giọt dầu]{.idx key="thí nghiệm giọt dầu"} nhỏ xíu [@millikan1913]. @fig:chg-millikan-apparatus cho thấy bố trí thí nghiệm của ông.

::: figure fig:chg-millikan-apparatus {fig=e1-01-millikan-apparatus width=1 interactive=millikan-drop alt="A cross-section of the Millikan apparatus. An atomizer sprays oil drops into a chamber above two horizontal brass plates, 16 mm apart. A few drops fall through a small hole in the upper plate. A lamp lights the space between the plates from the side, and a microscope looks at it from the front, with two cross-hairs about one centimetre apart. A battery of about 3400 volts connects to the plates through a switch. An X-ray tube to the side can make ions in the air between the plates."}
Dụng cụ của Millikan, vẽ đơn giản hóa từ hình vẽ của ông. Các giọt từ bình phun rơi qua một lỗ ở bản trên. Đèn làm mỗi giọt thành một điểm sáng trong kính hiển vi. Khi khóa ngắt, giọt rơi xuống; khi hai bản ở hiệu điện thế khoảng $\qty{3400}{V}$, giọt đi lên. Tia X thỉnh thoảng làm thay đổi điện tích của giọt. Hai bản cách nhau $\qty{16.00}{mm}$.
:::

Một bình phun tạo ra một làn sương dầu mịn phía trên hai bản kim loại nằm ngang. Vài giọt rơi qua một lỗ nhỏ vào khoảng giữa hai bản, và việc phun làm một số giọt tích điện. Millikan quan sát một giọt qua kính hiển vi và bấm giờ bằng đồng hồ bấm giây khi giọt đi giữa hai sợi chữ thập cách nhau khoảng $\qty{1}{cm}$. Khi không có hiệu điện thế trên hai bản, giọt rơi xuống. Với hiệu điện thế $V$ giữa hai bản cách nhau $d$, một giọt có điện tích $q$ chịu một lực điện có độ lớn $qV/d$ (Chương 2 và 4 cho thấy vì sao). Nếu bản trên và giọt mang điện trái dấu, lực này hướng lên, và với hiệu điện thế đủ lớn, giọt đi lên. Millikan cho cùng một giọt rơi xuống rồi đi lên hết lần này đến lần khác, trong nhiều giờ.

Một giọt nhỏ xíu đạt tốc độ không đổi gần như ngay lập tức, vì lực cản của không khí tăng theo tốc độ. Với một quả cầu nhỏ bán kính $a$ trong không khí có độ nhớt $\eta$, lực cản ở tốc độ $v$ là $6\pi\eta a v$ ([định luật Stokes]{.idx}). @fig:chg-drop-forces cho thấy các lực.

::: figure fig:chg-drop-forces {fig=e1-01-drop-forces width=1 alt="Two free-body diagrams of an oil drop. In the first, the drop falls at speed v1: the weight mg points down and the drag 6 pi eta a v1 points up, with equal lengths. In the second, the drop rises at speed v2: the electric force qV/d points up; the weight mg and the drag 6 pi eta a v2 both point down, and the up arrow equals the two down arrows together."}
Các lực tác dụng lên một giọt. (a) Rơi xuống khi hai bản không có điện: lực cản cân bằng trọng lượng. (b) Đi lên khi hai bản có điện: lực điện cân bằng trọng lượng và lực cản, lúc này hướng xuống. Ở tốc độ không đổi, hợp lực bằng không trong cả hai trường hợp.
:::

Millikan bấm giờ được hai tốc độ của một giọt, và hai tốc độ này cùng nhau cho điện tích của giọt. Ở tốc độ rơi không đổi $v_1$, lực cản cân bằng trọng lượng $mg$ (trừ đi lực đẩy Archimedes nhỏ của không khí). Ở tốc độ đi lên không đổi $v_2$, lực điện cân bằng trọng lượng và lực cản, lúc này hướng xuống:

$$
mg = 6\pi\eta a v_1, \qquad \frac{qV}{d} = mg + 6\pi\eta a v_2.
$$ {#eq:chg-drop-balance}

Thay phương trình thứ nhất vào phương trình thứ hai, rồi giải theo $q$:

$$
q = \frac{6\pi\eta a d}{V} \, (v_1 + v_2).
$$ {#eq:chg-drop-charge}

Với một giọt, $\eta$, $a$, $d$ và $V$ không đổi. Vậy điện tích của giọt tỉ lệ với $v_1 + v_2$. Cả hai tốc độ đều có được từ việc bấm giờ giọt trên cùng một quãng đường cố định $\ell$, với $v_1 = \ell/t_\mathrm{g}$ và $v_2 = \ell/t_\mathrm{F}$, nên $q$ tỉ lệ với $1/t_\mathrm{g} + 1/t_\mathrm{F}$. Khi giọt bắt được một ion và điện tích của nó thay đổi, thời gian đi lên $t_\mathrm{F}$ nhảy sang một giá trị mới.

::: experiment xp:chg-drop46 (Giọt 46)
Với giọt 46, Millikan bấm giờ lúc rơi 20 lần [@millikan1913, Table XI], với giá trị trung bình $t_\mathrm{g} = \qty{25.909}{s}$ và độ phân tán $\qty{0.07}{s}$. Ông bấm giờ lúc đi lên 19 lần, từ $\qty{10.3}{s}$ đến $\qty{226.6}{s}$, vì điện tích thay đổi trong lúc đo. @fig:chg-drop46 vẽ $1/t_\mathrm{g} + 1/t_\mathrm{F}$ cho mỗi lần đi lên. Mỗi giá trị là một số nguyên $n$ lần một đơn vị, $\qty{0.007165}{s^-1}$, với $n$ từ 6 đến 19. Các giá trị chia cho $n$ phân tán 0,3 phần trăm quanh đơn vị đó. Không giá trị nào rơi vào giữa hai bậc. Giọt không bao giờ mang nửa đơn vị, hay $6{,}5$ đơn vị. Đây là sự lượng tử hóa, thấy được qua các lần bấm giờ của một giọt.
:::

::: figure fig:chg-drop46 {fig=e1-01-drop46 width=1 alt="Two plots from drop 46 of Millikan. On the left, the sum 1/tg plus 1/tF in inverse seconds is plotted against the whole number n from 5 to 20. The 19 points lie on a straight line through the origin. On the right, the same sum divided by n is plotted against n, with error bars. Fifteen of the 19 points lie within one error bar of a horizontal line at 0.00717 per second."}
Một giọt, mười chín điện tích. Giọt 46 trong Bảng XI của Millikan [@millikan1913], tính từ các lần bấm giờ của ông. (a) Tổng $1/t_\mathrm{g} + 1/t_\mathrm{F}$ theo số nguyên $n$ làm các điểm nằm trên một đường thẳng đi qua gốc. (b) Tổng chia cho $n$. Thanh sai số lấy từ độ phân tán của 20 lần bấm giờ lúc rơi của Millikan, $\qty{0.07}{s}$ cho mỗi lần bấm giờ.
:::

Đơn vị trong @xp:chg-drop46 là một điện tích nguyên tố, nhưng để có $e$ tính bằng culông, ta cần bán kính $a$ trong @eq:chg-drop-charge. Bán kính này lấy từ tốc độ rơi: giọt là một quả cầu dầu có khối lượng riêng $\rho$, nên $mg = \tfrac{4}{3}\pi a^3 \rho g$, và phương trình thứ nhất của @eq:chg-drop-balance cho

$$
a = \sqrt{\frac{9 \eta v_1}{2 \rho g}}.
$$ {#eq:chg-drop-radius}

Khi đó $q$ trong @eq:chg-drop-charge tỉ lệ với $\eta a$, và $a$ tỉ lệ với $\eta^{1/2}$, nên $q$ tỉ lệ với $\eta^{3/2}$. Giá trị của $e$ phụ thuộc vào [độ nhớt của không khí]{.idx key="độ nhớt!của không khí"}. Hãy nhớ điều này cho phần sau.

## Bảng XX: giá trị của e

Định luật Stokes không chính xác với những giọt nhỏ nhất. Bán kính của chúng, từ khoảng nửa micrômét đến sáu micrômét, không lớn hơn bao nhiêu so với quãng đường một phân tử không khí đi được giữa hai lần va chạm, và ở áp suất $p$ thấp, quãng đường này tăng lên. Khi đó giọt trượt qua không khí một chút, và lực cản nhỏ hơn $6\pi\eta a v$. Millikan dùng những giọt có nhiều kích thước khác nhau và không khí ở nhiều áp suất khác nhau. Với mỗi giọt, ông tính một điện tích biểu kiến $e_1$ bằng định luật Stokes. Ông thấy rằng $e_1^{2/3}$ nằm trên một đường thẳng khi vẽ theo $1/(pa)$:

$$
e_1^{2/3} = e^{2/3} \left( 1 + \frac{b}{pa} \right),
$$ {#eq:chg-millikan-line}

với một hằng số $b$. Với một giọt lớn, $1/(pa)$ dần tới không, định luật Stokes trở nên chính xác, và $e_1$ trở thành $e$. Vậy đường thẳng cắt trục tung tại $e^{2/3}$.

::: example ex:chg-millikan-fit (Dữ liệu: $e$ từ Bảng XX)
Tệp `data/E1/millikan1913/extract/table20.csv` chứa Bảng XX đúng như Millikan đã in. Đường thẳng bình phương tối thiểu đi qua 58 điểm của @fig:chg-millikan-fit cắt trục tại $e^{2/3}$. Nâng tung độ gốc lên lũy thừa $3/2$ và đổi từ đơn vị của Millikan sang culông, bạn được

$$
e = \qty{1.5943e-19}{C}
$$

với độ bất định thống kê 0,07 phần trăm. Độ phân tán của các điểm quanh đường thẳng là 0,2 phần trăm, và các phần dư không cho thấy quy luật nào, nên đường thẳng của @eq:chg-millikan-line là phù hợp. Chính Millikan công bố $e = \qty{1.592e-19}{C}$ với độ bất định 0,2 phần trăm, trong đó có cả ước lượng của ông về sai số của độ nhớt, của khoảng cách giữa hai bản, của vôn kế và của các sợi chữ thập.
:::

::: figure fig:chg-millikan-fit {fig=e1-01-millikan-fit width=1 alt="Two stacked plots. The upper plot shows e1 to the power 2/3, in units of 10 to the minus 19 coulomb to the power 2/3, against 1 over p a, from 0 to 50 per pascal metre, for 58 drops. The points lie on a rising straight line. The line, drawn back to zero, meets the axis near 1.365. The lower plot shows the residuals of the points from the line. They scatter between about minus 0.5 and plus 0.4 percent with no pattern."}
Bảng XX của Millikan: 58 giọt trong 60 ngày [@millikan1913], theo đơn vị SI. (a) Điện tích biểu kiến, dưới dạng $e_1^{2/3}$, theo $1/(pa)$, cùng đường thẳng khớp. Đường thẳng cắt $1/(pa) = 0$ tại $e^{2/3}$. Thanh sai số là độ phân tán của các điểm quanh đường thẳng, như nhau cho mọi giọt, vì Millikan không cho độ bất định của từng giọt. (b) Các phần dư: các điểm trừ đi đường thẳng.
:::

Giá trị SI là $e = \const[full]{e}$. Giá trị của Millikan thấp hơn 0,6 phần trăm, gấp ba lần độ bất định mà ông công bố. @fig:chg-millikan-hist cho thấy sai số không nằm ở đâu. 58 giọt phân tán 0,3 phần trăm, nên giá trị trung bình của chúng có độ bất định thống kê chỉ 0,04 phần trăm. Một sai số chung cho mọi giọt không hiện ra trong độ phân tán. Ở đây đó là độ nhớt của không khí. Năm 1935, [Kellström]{.idx key="Kellström, G."} đo lại độ nhớt và thấy nó lớn hơn khoảng 0,4 phần trăm so với giá trị Millikan đã dùng [@kellstrom1935]. Vì $e$ tỉ lệ với $\eta^{3/2}$, một giá trị $\eta$ lớn hơn 0,4 phần trăm làm $e$ tăng 0,6 phần trăm, và khi đó số liệu của Millikan khớp với giá trị hiện đại. Một thí nghiệm cẩn thận có thể sai ở một đại lượng đầu vào, và chỉ một phép đo thứ hai, độc lập với nó, mới phát hiện được chỗ sai.

::: figure fig:chg-millikan-hist {fig=e1-01-millikan-hist width=1 alt="A histogram of the charge e of the 58 drops of Table XX after Millikan's correction, in units of 10 to the minus 19 coulomb, from 1.58 to 1.61. The bars form a narrow peak near 1.595. A vertical line marks the mean of the drops, and a second vertical line at 1.602 marks the exact SI value, to the right of all but five drops."}
Các giá trị $e$ từ 58 giọt của Bảng XX, mỗi giá trị đã hiệu chỉnh bằng $b$ của Millikan. Các giọt phân tán 0,3 phần trăm quanh giá trị trung bình. Giá trị SI của $e$ (đường bên phải) nằm cao hơn giá trị trung bình 0,5 phần trăm, ngoài gần như mọi giọt: các giọt có chung một sai số mà độ phân tán không cho thấy.
:::

::: check chk:chg-conservation
1. Một chiếc lược nhựa trung hòa được chải qua tóc bạn và nhận điện tích $-\qty{20}{nC}$. Điện tích của tóc bạn là bao nhiêu, và có bao nhiêu electron đã di chuyển?
2. Một vật có thể có điện tích $\qty{2.0e-19}{C}$ không? Giải thích.
3. Trong @eq:chg-drop-charge, điện tích của một giọt nhảy từ $10e$ lên $11e$. $v_1 + v_2$ thay đổi bao nhiêu lần?
:::
