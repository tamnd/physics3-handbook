---
title: Bảo toàn động lượng
source: content/M1-mechanics/05-momentum/02-conservation-of-momentum.md
source_hash: "3167fea1"
translator: agent:m1ch05
reviewed_by: ""
---

Hãy nhìn lại hai xe trên @fig:opening-cart-momenta. Trong va chạm, xe A mất động lượng và xe B nhận thêm động lượng, và phần mất bằng phần nhận trong phạm vi thanh sai số. Nguyên nhân là định luật 3 Newton. Trong lúc va chạm, A đẩy B và B đẩy A, và ở mỗi thời điểm hai lực này bằng nhau và ngược chiều.

## Hai vật

Gọi $\mathbf{F}_{AB}$ là lực của A lên B, và $\mathbf{F}_{BA}$ là lực của B lên A. Giả sử đó là những lực duy nhất tác dụng lên hai vật, hoặc các lực còn lại triệt tiêu nhau trên từng vật. Khi đó định luật 2 Newton @eq:second-law-momentum viết cho từng vật, cùng với định luật 3 Newton, cho
$$ \frac{\mathrm{d}\mathbf{p}_A}{\mathrm{d}t} = \mathbf{F}_{BA}, \qquad \frac{\mathrm{d}\mathbf{p}_B}{\mathrm{d}t} = \mathbf{F}_{AB} = -\mathbf{F}_{BA}. $$

@fig:two-body-forces cho hai lực này trong lúc hai xe va chạm.

::: figure fig:two-body-forces {fig=m1-05-two-body-forces width=1}
Trên: trong lúc va chạm, xe A đẩy xe B về phía trước và xe B đẩy xe A về phía sau. Dưới: thành phần $x$ của hai lực theo thời gian. Ở mỗi thời điểm chúng bằng nhau và ngược chiều, nên hai phần diện tích tô màu, tức xung lượng lên A và lên B, cũng bằng nhau và ngược dấu.
:::

::: derivation der:two-body-momentum (Động lượng của hai vật)
Hai vật A và B tác dụng lên nhau những lực tuân theo định luật 3 Newton, và không có hợp lực nào khác tác dụng lên vật nào. Khi đó tổng động lượng $\mathbf{p}_A + \mathbf{p}_B$ không đổi theo thời gian.
:::

::: proof
Cộng hai phương trình trên: $\mathrm{d}(\mathbf{p}_A + \mathbf{p}_B)/\mathrm{d}t = \mathbf{F}_{BA} + \mathbf{F}_{AB} = \mathbf{0}$. Một hàm vectơ có đạo hàm bằng không trên một khoảng thì không đổi trên khoảng đó, nên $\mathbf{p}_A + \mathbf{p}_B$ không đổi.
:::

::: lean der:two-body-momentum
Lean kiểm tra phát biểu cho hai vật A và B có khối lượng $m_A$ và $m_B$ không đổi, tuân theo định luật 2 Newton. Tại mỗi thời điểm, lực lên B bằng đối của lực lên A, và không có lực nào khác tác dụng. Khi đó $m_A\mathbf{v}_A + m_B\mathbf{v}_B$ tại mỗi thời điểm $t$ bằng giá trị của nó tại $t = 0$.
:::

Ta cũng thấy điều đó qua xung lượng. Xung lượng của B lên A và xung lượng của A lên B là diện tích dưới hai đường cong trên @fig:two-body-forces. Hai đường cong đối xứng gương với nhau, nên hai diện tích bằng nhau và ngược dấu. A mất bao nhiêu động lượng thì B nhận bấy nhiêu. Ta không cần biết dạng của lực, cũng không cần biết va chạm kéo dài bao lâu.

Hãy thử điều này với hai xe ở đầu chương. Xe A khối lượng $\qty{0.152}{kg}$ chạy với tốc độ $\qty{0.80}{m/s}$ về phía xe B khối lượng $\qty{0.148}{kg}$ đang đứng yên. Vậy tổng động lượng trước va chạm là $(\qty{0.152}{kg})(\qty{0.80}{m/s}) = \qty{0.1216}{kg m/s}$. Sau va chạm, hai xe cùng chạy với tốc độ $v$, và tổng động lượng là $(\qty{0.300}{kg})\,v$. Hai giá trị này bằng nhau, nên $v = \qty{0.1216}{kg m/s}/\qty{0.300}{kg} = \qty{0.405}{m/s}$. Tốc độ đo được sau va chạm phù hợp với giá trị này trong phạm vi thanh sai số $\qty{0.02}{m/s}$.

## Hệ và biên của hệ

Lập luận trên đúng với bất kì số vật nào, nhưng khi đó có nhiều lực, và ta phải nói rõ những lực nào triệt tiêu nhau. Vì thế trước hết ta chọn một *[hệ]{.idx key="hệ vật"}*: một tập hợp các vật mà ta vẽ bên trong một đường biên, như trên @fig:isolated-system-boundary. Lực giữa hai vật của hệ là nội lực. Lực của một vật ở ngoài biên lên một vật ở trong biên là ngoại lực. Ta tự chọn hệ, và chọn khéo thì bài toán trở nên dễ.

::: figure fig:isolated-system-boundary {fig=m1-05-isolated-system-boundary width=1}
Hệ gồm hai xe nằm trong một đường biên nét đứt. Lực mà hai xe tác dụng lên nhau là nội lực, và chúng triệt tiêu nhau từng cặp. Trọng lượng của hai xe và các phản lực pháp tuyến của sàn là ngoại lực; trên sàn nằm ngang, tổng của chúng bằng không.
:::

::: definition def:isolated-system (Hệ cô lập)
Một hệ vật là một **hệ cô lập** khi tổng các ngoại lực tác dụng lên hệ bằng không ở mọi thời điểm, $\mathbf{F}_\text{ext} = \sum \mathbf{F}_\text{external} = \mathbf{0}$.
:::

::: derivation der:momentum-conservation (Bảo toàn động lượng)
Với một hệ gồm $N$ chất điểm có các nội lực tuân theo định luật 3 Newton,
$$ \frac{\mathrm{d}\mathbf{p}_\text{tot}}{\mathrm{d}t} = \mathbf{F}_\text{ext}, $$ {#eq:system-momentum}
trong đó $\mathbf{p}_\text{tot}$ là tổng động lượng và $\mathbf{F}_\text{ext}$ là tổng các ngoại lực. Nói riêng, tổng động lượng của một hệ cô lập không đổi.
:::

::: proof
Gọi $\mathbf{F}_{ji}$ là lực của chất điểm $j$ lên chất điểm $i$, và $\mathbf{F}^\text{ext}_i$ là ngoại lực lên chất điểm $i$. Định luật 2 Newton cho chất điểm $i$ là $\mathrm{d}\mathbf{p}_i/\mathrm{d}t = \mathbf{F}^\text{ext}_i + \sum_{j \neq i} \mathbf{F}_{ji}$. Cộng $N$ phương trình này. Các vế trái cộng lại thành $\mathrm{d}\mathbf{p}_\text{tot}/\mathrm{d}t$. Ở vế phải, các ngoại lực cộng lại thành $\mathbf{F}_\text{ext}$. Các nội lực đi thành từng cặp $\mathbf{F}_{ji} + \mathbf{F}_{ij}$, và theo định luật 3 Newton mỗi cặp bằng không. Ta được @eq:system-momentum. Nếu $\mathbf{F}_\text{ext} = \mathbf{0}$ ở mọi thời điểm thì $\mathbf{p}_\text{tot}$ có đạo hàm bằng không, nên $\mathbf{p}_\text{tot}$ không đổi.
:::

::: lean der:momentum-conservation
Lean kiểm tra hai phần cho một hệ có hữu hạn chất điểm. Chất điểm $i$ tuân theo định luật 2 Newton với hợp lực $\sum_j \mathbf{F}_{ji} + \mathbf{F}^\text{ext}_i$, và các nội lực tuân theo định luật 3 Newton, $\mathbf{F}_{ji} = -\mathbf{F}_{ij}$. Khi đó đạo hàm của $\mathbf{p}_\text{tot}$ tại mỗi thời điểm bằng tổng các ngoại lực. Khi mọi ngoại lực bằng không, $\mathbf{p}_\text{tot}$ tại mỗi thời điểm bằng giá trị của nó tại $t = 0$.
:::

Đây là định luật **bảo toàn động lượng**. Định luật đúng cho từng thành phần riêng rẽ. Với các vật trên đường ray nằm ngang hay các vật rơi tự do, chỉ có các ngoại lực theo phương thẳng đứng là không triệt tiêu nhau. Khi đó thành phần nằm ngang của $\mathbf{p}_\text{tot}$ vẫn giữ nguyên.

Định luật đúng với mọi loại nội lực. Lò xo, đất nặn, keo dán, ma sát giữa các vật và các vụ nổ đều cho những lực triệt tiêu nhau từng cặp. Trong một va chạm mà các vật dính vào nhau và nóng lên, năng lượng chuyển động bị mất, nhưng động lượng thì không. Chương về va chạm dùng cả hai điều này cùng lúc.

## Các sự kiện ngắn

Không hệ thật nào cô lập hoàn toàn. Hai xe ở đầu chương lăn với một chút ma sát, và quả bóng trong cú sút vẫn chịu trọng lượng của nó. Vậy ta có được dùng định luật cho chúng không? Với một sự kiện ngắn thì được. Theo @eq:system-momentum, độ biến thiên của $\mathbf{p}_\text{tot}$ trong khoảng thời gian $\Delta t$ là xung lượng của ngoại lực, nhiều nhất bằng $\mathbf{F}_\text{ext}\,\Delta t$. Trong một sự kiện ngắn, nội lực lớn, còn ngoại lực vẫn giữ độ lớn thông thường. Vì thế xung lượng của ngoại lực trong khoảng thời gian ngắn ấy là nhỏ.

Với cú sút, @ex:kick-impulse cho thấy xung lượng của trọng lượng quả bóng bằng 0,3 phần trăm xung lượng của chân. Với hai xe, ma sát lăn của sàn làm chúng chậm lại khoảng $\qty{0.02}{m/s^2}$. Trong $\qty{0.6}{s}$ của bản ghi, ma sát làm $p_\text{tot}$ thay đổi $(\qty{0.300}{kg})(\qty{0.02}{m/s^2})(\qty{0.6}{s}) = \qty{0.0036}{kg m/s}$, tức 3 phần trăm, cỡ một thanh sai số của tổng. Trong chính lúc va chạm, chỉ kéo dài nhiều nhất khoảng $\qty{12}{ms}$ (@lab:toy-car-collisions), độ thay đổi còn nhỏ hơn ít nhất năm mươi lần. Vì thế ta dùng định luật bảo toàn động lượng cho một sự kiện ngắn, từ ngay trước đến ngay sau sự kiện, kể cả khi có ngoại lực.

## Sự giật lùi

Khi bạn bắn súng trường, báng súng giật lùi vào vai bạn. Trước phát bắn, súng và viên đạn đứng yên, và tổng động lượng bằng không. Khí thuốc súng đẩy viên đạn về phía trước và đẩy súng về phía sau, nhưng đó đều là nội lực. Vì thế ngay sau phát bắn, tổng động lượng vẫn bằng không. Viên đạn mang động lượng về phía trước, nên súng phải mang một động lượng cùng độ lớn về phía sau. Đó là **sự giật lùi**. @fig:recoil-gun cho động lượng của một khẩu súng trường và viên đạn của nó.

::: figure fig:recoil-gun {fig=m1-05-recoil-gun width=1}
Một khẩu súng trường và viên đạn trước và sau phát bắn. Trước khi bắn, tổng động lượng bằng không. Sau khi bắn, động lượng của viên đạn hướng sang phải và động lượng của súng hướng sang trái có cùng độ lớn, $\qty{8}{kg m/s}$, và tổng của chúng vẫn bằng không.
:::

::: example ex:rifle-recoil (Sự giật lùi của súng trường)
Một khẩu súng trường khối lượng $m_r = \qty{4.0}{kg}$ bắn một viên đạn khối lượng $m_b = \qty{10}{g}$ với tốc độ $v_b = \qty{800}{m/s}$. Chọn trục $x$ theo chiều chuyển động của viên đạn. Tổng động lượng bằng không trước phát bắn và ngay sau phát bắn, nên $m_b v_b + m_r v_r = 0$, và
$$ v_r = -\frac{m_b v_b}{m_r}. $$
Thay số, $v_r = -(\qty{0.010}{kg})(\qty{800}{m/s})/(\qty{4.0}{kg}) = -\qty{2.0}{m/s}$, nên súng lùi về sau với tốc độ $\qty{2.0}{m/s}$. Người bắn tì chặt súng vào vai. Khi đó súng và thân người, tổng cộng khoảng $\qty{80}{kg}$, cùng lùi với tốc độ chỉ $\qty{0.1}{m/s}$. Mô hình này bỏ qua khí thuốc súng. Khí ra khỏi nòng nhanh hơn viên đạn và cũng mang động lượng, nên một khẩu súng thật giật lùi nhanh hơn một chút.
:::

::: example ex:ice-throw (Ném trên mặt băng)
Một người khối lượng $\qty{60}{kg}$ đứng yên trên mặt băng trơn và ném một quả bóng $\qty{5.0}{kg}$ về phía trước với tốc độ $\qty{8.0}{m/s}$. Mặt băng hầu như không tác dụng lực theo phương ngang, nên động lượng theo phương ngang vẫn bằng không: $(\qty{60}{kg})\,v + (\qty{5.0}{kg})(\qty{8.0}{m/s}) = 0$. Người đó trượt về phía sau với $v = -\qty{0.67}{m/s}$.
:::

Bây giờ hãy quay lại dự đoán của bạn về người trên ván trượt. Người đó chuyển động về phía sau. Hai động lượng bằng nhau và ngược chiều, nên tốc độ tỉ lệ nghịch với khối lượng. Một người $\qty{60}{kg}$ ném một quả bóng $\qty{10}{kg}$ thì lùi với tốc độ bằng một phần sáu tốc độ của quả bóng. Với cùng tốc độ ném, quả bóng càng nặng thì người lùi càng nhanh, như @fig:skater-throws-ball cho thấy. Tổng động lượng của người và quả bóng vẫn bằng không. Điểm nằm giữa hai vật mà @sec:centre-of-mass gọi là khối tâm thì đứng yên.

::: figure fig:skater-throws-ball {fig=m1-05-skater-throws-ball interactive=skater-throws-ball width=1}
Một người $\qty{60}{kg}$ trên ván trượt ném một quả bóng với tốc độ $\qty{3}{m/s}$, với ba khối lượng của quả bóng: $\qty{2}{kg}$, $\qty{10}{kg}$ và $\qty{30}{kg}$. Hình vẽ cho các vị trí một giây sau cú ném. Người lăn về sau với tốc độ $\qty{0.1}{m/s}$, $\qty{0.5}{m/s}$ và $\qty{1.5}{m/s}$. Đường nét đứt, đặt ở khối tâm của người và quả bóng, đứng yên. Trên trang web, bạn chọn được hai khối lượng và tốc độ ném.
:::

Định luật bảo toàn động lượng là một trong những định luật được kiểm nghiệm kĩ nhất của vật lí. Nó đúng trong va chạm của ô tô, của nguyên tử và của các hạt cơ bản. Về sau trong giáo trình này, có hai giới hạn cần lưu ý. Ở tốc độ gần tốc độ ánh sáng, động lượng không còn là $m\mathbf{v}$, và thuyết tương đối cho dạng đúng của nó. Giữa các điện tích đang chuyển động, các lực không phải lúc nào cũng bằng nhau và ngược chiều, vì trường điện từ cũng mang động lượng. Khi đó định luật đúng cho các điện tích và trường gộp lại.

::: check chk:momentum-conservation
1. Một xe đẩy $\qty{2.0}{kg}$ chạy với tốc độ $\qty{3.0}{m/s}$ đâm vào một xe đẩy $\qty{1.0}{kg}$ đang đứng yên, và hai xe dính vào nhau. Sau va chạm chúng chạy nhanh bao nhiêu?
2. Bạn đứng trên một mặt ao đóng băng không có ma sát, cách bờ $\qty{10}{m}$. Làm cách nào để bạn vào được bờ?
3. Một hòn đá rơi xuống đất. Động lượng của hòn đá có được bảo toàn không? Động lượng của hòn đá và Trái Đất gộp lại có được bảo toàn không?
:::
