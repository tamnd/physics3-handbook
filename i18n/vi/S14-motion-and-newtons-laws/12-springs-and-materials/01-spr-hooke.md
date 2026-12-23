---
title: Định luật Hooke
source: content/S14-motion-and-newtons-laws/12-springs-and-materials/01-spr-hooke.md
source_hash: "382ee671"
translator: agent
reviewed_by: ""
---

Treo lò xo vào một cái móc, rồi lần lượt treo thêm từng quả nặng như nhau. Mỗi quả nặng mới kéo lò xo dài thêm một chút, và bạn đo được nó dài thêm bao nhiêu bằng thước. Mục này biến các phép đo ấy thành một quy tắc, tìm chỗ quy tắc hết đúng, và dùng nó để làm lực kế.

## Độ giãn và vật treo

Lò xo không treo vật có chiều dài tự nhiên, và nó dài ra khi có vật treo vào. Độ giãn $x$ của lò xo bằng chiều dài mới trừ chiều dài tự nhiên. Trong chương này, kí hiệu $x$ chỉ độ giãn này, không chỉ vị trí.

@fig:spr-loads vẽ lò xo có chiều dài tự nhiên \qty{10.0}{cm}, với tối đa ba quả nặng \qty{100}{g}. Quả nặng thứ nhất làm lò xo giãn \qty{3.9}{cm}, rồi quả thứ hai và quả thứ ba mỗi quả làm nó giãn thêm \qty{3.9}{cm}. Vật treo tăng từng bước bằng nhau thì độ giãn cũng tăng từng bước bằng nhau. Vậy độ giãn tăng tỉ lệ thuận với vật treo.

::: figure fig:spr-loads {fig=s14-12-loads width=1}
Cùng một lò xo khi không treo vật và khi treo một, hai, ba quả nặng \qty{100}{g}, vẽ theo tỉ lệ bên cạnh thước. Đường nét đứt đánh dấu đầu dưới của lò xo khi không treo vật. Hãy nhìn khoảng cách giữa các đầu dưới của lò xo: chúng đều bằng nhau.
:::

Lực nào làm lò xo giãn? Vật treo đứng yên, nên hợp lực tác dụng lên nó bằng không (@sec:inr-equilibrium). Lò xo kéo vật lên mạnh đúng bằng trọng lượng kéo vật xuống. Theo định luật 3, vật kéo lò xo xuống với một lực cùng độ lớn (@law:trd-third-law). Vậy lực tác dụng lên lò xo bằng trọng lượng của vật treo: \qty{0.981}{N} cho mỗi quả nặng \qty{100}{g}.

## Định luật Hooke

Lò xo của @fig:spr-loads giãn \qty{4.0}{cm} cho mỗi niutơn, và nhiều lò xo, dây kim loại và thanh khác cũng như vậy. Quy tắc này có tên gọi và một điều kiện.

::: law law:spr-hooke (Định luật Hooke) {evidence=lab:spr-wire-modulus lean="none: an empirical law with a limit; the evidence is the loaded spring of this section, the wire of the lab and every spring that is used to measure a force"}
Dưới giới hạn tỉ lệ, lực làm lò xo giãn tỉ lệ thuận với độ giãn của lò xo.
:::

Viết bằng kí hiệu, **định luật Hooke** là

$$ F = k x , $$ {#eq:spr-hooke}

trong đó $F$ là độ lớn của lực tác dụng lên lò xo và $x$ là độ giãn của lò xo. Số $k$ là **độ cứng** của lò xo. Nó là lực ứng với mỗi mét độ giãn, nên đơn vị của nó là niutơn trên mét, N/m. Lò xo cứng có $k$ lớn và cần lực lớn cho độ giãn nhỏ, còn lò xo mềm có $k$ nhỏ. Lò xo của @fig:spr-loads có $k = \qty{25}{N/m}$: lực \qty{1}{N} làm nó giãn \qty{4}{cm}.

Định luật cũng đúng khi bạn nén lò xo: khi đó $x$ là lượng lò xo ngắn đi, và lò xo đẩy lại. Trong cả hai trường hợp, lực của lò xo lên vật ở đầu lò xo hướng về phía chiều dài tự nhiên. Đây là lực đẩy của lò xo ở @sec:wgt-normal, nơi các nguyên tử của mặt bàn hoạt động như những lò xo nhỏ và cứng.

Robert Hooke tìm ra quy tắc này vào khoảng năm 1660. Năm 1676, ông in nó dưới dạng câu đố gồm các chữ cái bị xáo trộn, "ceiiinosssttuu". Thời đó, đây là cách thường dùng để giữ quyền với một ý tưởng trước khi công bố. Hai năm sau, ông cho lời giải bằng tiếng Latin: "ut tensio, sic vis", nghĩa là "giãn bao nhiêu, lực bấy nhiêu" [@hooke1678, p. 1]. Ông treo một cuộn dây kim loại lên cây đinh và đặt quả cân vào cái đĩa ở đầu dưới cuộn dây. Nếu một aoxơ làm cuộn dây giãn một line, tức một phần mười hai inch, thì hai aoxơ làm nó giãn hai line. Chữ "tensio" của Hooke nghĩa là độ giãn, không phải lực căng ở @sec:spr-tension.

## Đồ thị và các giới hạn

Vẽ lực tác dụng lên lò xo theo chiều dọc, theo độ giãn của lò xo theo chiều ngang. Khi đó @eq:spr-hooke cho một đường thẳng đi qua gốc tọa độ, và độ dốc của nó là độ cứng $k$, @fig:spr-hooke-graph. Lò xo cứng cho đường dốc, còn lò xo mềm cho đường thoải. Đây là cách tìm $k$ từ nhiều số đo: kẻ đường thẳng tốt nhất đi qua gốc tọa độ, như ở bài thực hành của @sec:drg-cases-lab.

::: figure fig:spr-hooke-graph {fig=s14-12-hooke-graph width=0.9 interactive=spr-hooke}
Lực tác dụng lên lò xo của @fig:spr-loads theo độ giãn của nó. Các chấm ứng với từ một đến bảy quả nặng \qty{100}{g}. Đường thẳng tới P, giới hạn tỉ lệ, và cong sau điểm đó. E là giới hạn đàn hồi. Đường nét đứt cho thấy lò xo khi bỏ dần bảy quả nặng ra. Hãy nhìn chỗ nó gặp trục độ giãn.
:::

Đường thẳng không kéo dài mãi. Qua một điểm P, đường cong đi, và mỗi niutơn mới làm lò xo giãn nhiều hơn trước. Lực lớn nhất mà độ giãn còn tỉ lệ thuận với lực là **giới hạn tỉ lệ** [@ling2016, Section 12.4]. Định luật Hooke chỉ đúng dưới giới hạn này. Với lò xo trong hình, giới hạn này là \qty{5.5}{N}, nằm giữa trọng lượng của năm và sáu quả nặng.

Quá P một chút là điểm thứ hai, E. Tới E, lò xo trở về chiều dài tự nhiên khi bạn bỏ vật treo ra. Lực lớn nhất mà vật vẫn trở về chiều dài tự nhiên là **giới hạn đàn hồi**. Quá giới hạn này, lò xo giữ lại một độ giãn vĩnh viễn. Giới hạn đàn hồi của lò xo này là \qty{6.0}{N}, nên sau sáu quả nặng nó vẫn như mới. Bảy quả nặng đưa nó vượt quá E. Khi bỏ chúng ra, lò xo vẫn dài hơn lúc đầu khoảng \qty{5.6}{cm}. Lò xo đã bị kéo quá giới hạn đàn hồi là lò xo hỏng, và độ cứng cũ của nó không còn đúng nữa.

Trong hình động của @fig:spr-hooke-graph, bạn thêm từng quả nặng và xem lò xo cùng điểm trên đồ thị dịch chuyển.

## Lực kế

Lực kế, hay cân lò xo, là lò xo đặt trong ống, có thang đo bên cạnh, @fig:spr-forcemeter. Chương 6 đã dùng nó để đo lực (@sec:inr-force). Vì sao thang đo của nó có các vạch cách đều? Định luật Hooke cho câu trả lời: lò xo của lực kế đo tới \qty{10}{N} có $k = \qty{100}{N/m}$, nên mỗi niutơn làm nó giãn \qty{1}{cm}. Vậy các vạch 1, 2, 3 niutơn, và cứ thế, cách đều nhau \qty{1}{cm}. Cái túi \qty{0.50}{kg} kéo kim chỉ tới \qty{4.9}{N}.

::: figure fig:spr-forcemeter {fig=s14-12-forcemeter width=0.9}
(a) Lực kế có vỏ được cắt mở để thấy lò xo, với thang đo chia đều từ 0 tới \qty{10}{N}. (b) Cùng lực kế đó với một cái túi treo trên móc. Hãy nhìn kim chỉ: lò xo dài hơn, và kim chỉ đã đi xuống dọc thang đo.
:::

Thang đo chỉ đúng tới giới hạn tỉ lệ của lò xo. Đừng bao giờ treo vật vượt quá vạch cuối. Lò xo có thể vượt quá giới hạn đàn hồi, và khi đó mọi số chỉ đều sai.

## Độ cứng từ hai vật treo

Bạn thường biết các vật treo và các chiều dài của lò xo, nhưng không biết chiều dài tự nhiên của nó. Khi đó hiệu của hai số đo cho độ cứng, vì chiều dài tự nhiên bị triệt tiêu.

::: example ex:spr-k (Độ cứng từ hai vật treo)
Lò xo treo vào một cái móc. Với vật treo \qty{0.200}{kg}, lò xo dài \qty{15.0}{cm}, còn với vật treo \qty{0.500}{kg}, nó dài \qty{21.0}{cm}, @fig:spr-k-example. Cả hai vật treo đều dưới giới hạn tỉ lệ của lò xo. Tìm độ cứng và chiều dài tự nhiên của lò xo.

Dữ kiện: $m_1 = \qty{0.200}{kg}$, $L_1 = \qty{0.150}{m}$, $m_2 = \qty{0.500}{kg}$, $L_2 = \qty{0.210}{m}$, $g = \const{g}$.

Ước lượng: phần thêm \qty{0.3}{kg} nặng khoảng \qty{3}{N} và làm lò xo dài thêm \qty{6}{cm}, nghĩa là khoảng \qty{0.5}{N} cho mỗi xentimét, tức \qty{50}{N} cho mỗi mét.

Vật treo thêm làm trọng lượng tăng thêm $(m_2 - m_1) g = \qty{2.943}{N}$, và lò xo dài thêm $L_2 - L_1 = \qty{0.060}{m}$. Theo @eq:spr-hooke, lực thêm chia cho độ giãn thêm bằng $k$:
$$ k = \frac{(m_2 - m_1) g}{L_2 - L_1} = \qty{49.05}{N/m} \approx \qty{49}{N/m} . $$

Vật treo thứ nhất, có trọng lượng $m_1 g = \qty{1.962}{N}$, cho độ giãn $x_1 = m_1 g / k = \qty{0.0400}{m}$. Vậy chiều dài tự nhiên là
$$ L_1 - x_1 = \qty{0.110}{m} = \qty{11.0}{cm} . $$

Đơn vị: niutơn chia cho mét cho N/m.

Kiểm tra: kết quả gần với ước lượng. Vật treo thứ hai cho độ giãn $m_2 g / k = \qty{0.100}{m}$, và $\qty{11.0}{cm} + \qty{10.0}{cm} = \qty{21.0}{cm}$, đúng bằng chiều dài thứ hai.
:::

::: figure fig:spr-k-example {fig=s14-12-k-example width=0.9}
Lò xo của @ex:spr-k với hai vật treo, bên cạnh thước. (a) Vật treo \qty{0.200}{kg}. (b) Vật treo \qty{0.500}{kg}. Đường nét đứt đánh dấu đầu dưới của lò xo khi không treo vật. Hãy nhìn phần dài thêm do vật treo thêm gây ra.
:::

::: check chk:spr-hooke
1. Lò xo có $k = \qty{40}{N/m}$. Tìm độ giãn của nó khi chịu lực \qty{2.0}{N}.
2. Lò xo giãn \qty{3.0}{cm} khi chịu lực \qty{6.0}{N}. Tìm độ cứng của nó.
3. Lò xo A có $k = \qty{20}{N/m}$ và lò xo B có $k = \qty{80}{N/m}$. Lò xo nào cứng hơn, và dưới cùng một lực, lò xo kia giãn xa gấp mấy lần?
4. Lò xo bị treo vật vượt quá giới hạn đàn hồi, rồi được bỏ vật ra. Bạn thấy gì?
5. Lò xo của một lực kế có $k = \qty{50}{N/m}$. Trên thang đo, các vạch cho mỗi niutơn cách nhau bao xa?
:::
