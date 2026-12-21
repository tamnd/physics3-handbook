---
title: Định luật 1
source: content/M1-mechanics/03-newtons-laws/01-first-law.md
source_hash: "37a66788"
translator: agent:m1ch03
reviewed_by: ""
---

Hãy quay lại ba đường ray của @fig:opening-cart-tracks. Mỗi lần sàn cọ xát ít hơn, xe mất tốc độ chậm hơn. Sự cọ xát của sàn và lực cản của không khí là các lực, và lực càng nhỏ thì vận tốc thay đổi càng ít. Hãy đi đến cuối dãy này: khi không có cọ xát và không có không khí, tốc độ hoàn toàn không đổi. Không ai có một đường ray không ma sát, nên điểm cuối của dãy là một phép ngoại suy. Phần còn lại của mục này giải thích vì sao các nhà vật lý tin vào phép ngoại suy đó, và nó đúng trong những hệ quy chiếu nào.

## Các mặt phẳng nghiêng của Galileo

[Galileo Galilei]{.idx key="Galileo"} đã làm cùng phép ngoại suy đó với một quả bóng lăn trên các mặt phẳng nghiêng [@galilei1914, Third and Fourth Days]. Cho một quả bóng lăn xuống một mặt nghiêng rồi lăn lên một mặt nghiêng thứ hai, như trên @fig:ramps-thought-experiment. Với các mặt nghiêng nhẵn, quả bóng lên mặt thứ hai đến gần đúng độ cao mà nó bắt đầu lăn. Bây giờ làm cho mặt nghiêng thứ hai thoải hơn. Quả bóng vẫn lên đến gần cùng độ cao đó, nên nó lăn một quãng dài hơn dọc mặt nghiêng rồi mới dừng. Làm mặt thứ hai thoải hơn nữa, quãng đường lại dài hơn nữa. Khi mặt thứ hai nằm ngang, quả bóng không bao giờ lên lại được độ cao ban đầu. Nó lăn tiếp, và khi không có ma sát, nó lăn mãi với tốc độ mà nó có ở chân mặt nghiêng.

::: figure fig:ramps-thought-experiment {fig=m1-03-ramps-thought-experiment interactive=ramps-thought-experiment width=1 alt="Một quả bóng lăn xuống một mặt nghiêng bên trái từ độ cao h. Bên phải, ba mặt nghiêng thứ hai có độ dốc nhỏ dần đi lên đến cùng độ cao h, ở những khoảng cách xa dần. Một đường ray thứ tư nằm ngang chạy tới mép phải và không có điểm kết thúc."}
Các mặt phẳng nghiêng của Galileo. Một quả bóng thả ra ở độ cao $h$ lên mỗi mặt nghiêng thứ hai đến cùng độ cao $h$ khi không có ma sát. Độ dốc càng nhỏ, quả bóng lăn càng xa; trên đường nằm ngang, nó không bao giờ dừng. Trên trang web, bạn đặt độ dốc của mặt nghiêng thứ hai và xem quả bóng lăn.
:::

Các mặt nghiêng cho thấy một quy luật, và quy luật đó cần được kiểm tra. Các mặt nghiêng không bao giờ hết ma sát, và quả bóng lên đến độ cao hơi thấp hơn độ cao ban đầu. [Đệm khí]{.idx key="đệm khí"} là phép kiểm tra hiện đại. @fig:air-track-coast cho thấy một xe trượt tự chạy trên đệm khí nằm ngang sau một cú đẩy. Trong phạm vi các vạch sai số của bản ghi, tốc độ của xe không đổi trên suốt chiều dài đường ray.

::: figure fig:air-track-coast {fig=m1-03-air-track-coast width=0.9 alt="Các điểm có thanh sai số biểu diễn tốc độ theo thời gian của một xe trượt trên đệm khí nằm ngang, từ 0 đến 3 giây. Mọi điểm đều nằm gần 0,50 mét trên giây. Một đường nằm ngang đi qua chúng nằm trong các thanh sai số."}
Một xe trượt tự chạy trên đệm khí nằm ngang. Các điểm là tốc độ lấy từ một video điện thoại mô phỏng, 30 khung hình mỗi giây, với sai số \qty{1}{mm} ở mỗi vị trí; mỗi vạch là một độ bất định chuẩn. Đường thẳng là tốc độ không đổi \qty{0.50}{m/s}, và các điểm phân tán quanh nó khoảng một vạch. Bài thí nghiệm của chương này hướng dẫn bạn tự lấy một bản ghi như vậy.
:::

## Quán tính và định luật 1

Một vật giữ nguyên vận tốc của nó nếu không có gì tác dụng lên nó. Tính chất này của vật chất gọi là **quán tính**. Từ tiếng Anh *inertia* đến từ tiếng Latinh *iners*, nghĩa là "lười, không hoạt động": vật không tự làm gì để thay đổi chuyển động của chính nó. Vật đang đứng yên thì tiếp tục đứng yên, và vật đang chuyển động thì tiếp tục đi thẳng với tốc độ không đổi. Trạng thái nghỉ không có gì đặc biệt: đó là chuyển động với vận tốc $\mathbf{v} = \mathbf{0}$.

Ta gọi tác dụng làm thay đổi vận tốc của vật là lực. @sec:force-and-mass trình bày cách đo lực. Ở đây ta chỉ cần ý tưởng rằng mỗi lực đều do một vật khác gây ra: sàn, không khí, sợi dây, Trái Đất. Một vật ở xa mọi vật khác thì không có lực nào tác dụng lên nó. Một vật cũng có thể chịu nhiều lực triệt tiêu nhau, như quyển sách nằm trên bàn.

::: law law:newton-first (Định luật 1 Newton) {evidence=lab:cart-second-law}
Trong một hệ quy chiếu quán tính, một vật có hợp lực tác dụng bằng không thì chuyển động với vận tốc không đổi: nó tiếp tục đứng yên, hoặc chuyển động thẳng với tốc độ không đổi.
:::

Phát biểu trên là **định luật 1 Newton**. Nó dùng cụm từ "hệ quy chiếu quán tính", mà ta định nghĩa ngay sau đây, và "hợp lực", tức tổng của mọi lực tác dụng lên vật, mà @sec:force-and-mass định nghĩa.

::: lean law:newton-first
Lean phát biểu định luật 1 cho một vật có vị trí $\mathbf{r}(t)$ với đạo hàm là vận tốc $\mathbf{v}(t)$ tại mỗi thời điểm: nếu hợp lực bằng không tại mọi thời điểm, thì $\mathbf{v}(t) = \mathbf{v}(0)$. Các vị trí là vectơ của một không gian định chuẩn thực bất kì, nên phát biểu đúng trong một, hai hay ba chiều. Lean cũng kiểm tra một chứng minh rằng định luật 2 của @sec:second-law với khối lượng $m > 0$ cho định luật 1. Hệ quy chiếu quán tính không nằm trong phát biểu. Lean lấy vị trí và vận tốc mà một hệ quy chiếu quán tính đo được, và thí nghiệm, không phải Lean, cho thấy các hệ như vậy tồn tại.
:::

## Hệ quy chiếu quán tính

Vận tốc luôn được đo đối với một hệ quy chiếu: một hệ trục và các đồng hồ gắn với một vật nào đó, chẳng hạn mặt đất hay một ô tô (Chương 2 của tập này). Định luật 1 không thể đúng trong mọi hệ quy chiếu. @fig:inertial-and-not cho thấy lý do. Một đĩa trượt trượt trên mặt băng nhẵn, không có gì đẩy nó sang ngang. Nhìn từ mặt đất, đĩa chuyển động thẳng với tốc độ không đổi, đúng như định luật 1 nói. Nhìn từ một bàn xoay quay phía trên mặt băng, cũng đĩa đó chuyển động trên một đường cong. Trong hệ quy chiếu của bàn xoay, vận tốc của đĩa thay đổi, nhưng không có vật nào đẩy đĩa. Sự thay đổi đó đến từ sự quay của hệ quy chiếu, không phải từ một lực.

::: figure fig:inertial-and-not {fig=m1-03-inertial-and-not width=1 alt="Hai hình. Bên trái: trong hệ quy chiếu mặt đất, quỹ đạo của một đĩa trượt là một đường thẳng với các chấm cách đều nhau. Bên phải: trong hệ quy chiếu của một bàn quay, quỹ đạo của cùng đĩa trượt đó cuộn thành một đường cong, với các chấm cách nhau không đều."}
Một đĩa trượt, hai hệ quy chiếu. (a) Trong hệ quy chiếu mặt đất, đĩa chuyển động thẳng với tốc độ \qty{0.50}{m/s}; các chấm đánh dấu vị trí của đĩa sau mỗi \qty{0.2}{s}. (b) Trong hệ quy chiếu của một bàn quay với tốc độ góc 0,5 rad/s, cũng chuyển động đó là một đường cong. Không có lực nào uốn cong nó: hệ quy chiếu quay bên dưới đĩa.
:::

::: definition def:inertial-frame (Hệ quy chiếu quán tính)
**Hệ quy chiếu quán tính** là hệ quy chiếu trong đó một vật không chịu lực nào thì chuyển động với vận tốc không đổi.
:::

Định nghĩa và định luật 1 đi cùng nhau. Định luật 1 nói rằng hệ quy chiếu quán tính tồn tại, còn định nghĩa cho biết cách tìm một hệ như vậy. Hãy quan sát những vật mà không vật nào khác đẩy hay kéo, rồi chọn hệ quy chiếu trong đó chúng chuyển động thẳng với tốc độ không đổi. Chương 2 của tập này đã chỉ ra rằng hai hệ quy chiếu chuyển động với vận tốc không đổi đối với nhau đo được cùng một gia tốc cho mọi vật. Vì vậy, nếu hệ $S$ là quán tính thì mọi hệ $S'$ chuyển động với vận tốc không đổi đối với $S$ cũng là quán tính. Một hệ quy chiếu tăng tốc, giảm tốc hay quay đối với $S$ thì không phải là hệ quán tính.

## Mặt đất có phải là hệ quy chiếu quán tính không?

Mặt đất quay cùng Trái Đất mỗi ngày một vòng, và Trái Đất chuyển động quanh Mặt Trời mỗi năm một vòng. Vì vậy hệ quy chiếu mặt đất không hoàn toàn là quán tính. Câu hỏi là sai số lớn đến đâu.

::: estimate est:ground-frame-error (Mặt đất khác hệ quy chiếu quán tính bao nhiêu)
Một điểm trên xích đạo chuyển động trên đường tròn bán kính $R = \const[4]{R_E}$ với tốc độ góc của Trái Đất, $\omega = \qty{7.292e-5}{rad/s}$. Gia tốc của nó hướng về trục Trái Đất là
$$ a = \omega^2 R. $$
Vậy $a = \qty{0.0339}{m/s^2}$. Gia tốc này bằng 0,35 phần trăm của $g = \const{g}$. Tâm Trái Đất chuyển động quanh Mặt Trời trên một đường gần tròn bán kính $r = \const[4]{au}$ trong một năm, tức $T = \qty{3.156e7}{s}$. Gia tốc của nó là $a = 4\pi^2 r / T^2 = \qty{5.93e-3}{m/s^2}$, bằng 0,06 phần trăm của $g$. Kiểm tra đơn vị: $(\text{rad/s})^2 \cdot \text{m} = \text{m/s}^2$, vì radian là một số thuần túy.
:::

Vậy hệ quy chiếu mặt đất là quán tính với sai số khoảng 3 phần nghìn của $g$. Với một xe đẩy, một quả bóng hay một ô tô, sai số này nhỏ hơn sai số của phép đo, và trong các Chương 3 đến 12, ta coi mặt đất là một hệ quy chiếu quán tính. Với một con lắc dao động trong nhiều giờ, với gió và với đạn pháo bắn xa, sai số này có ảnh hưởng. Chương 13 đo nó bằng con lắc Foucault. Hệ quy chiếu trong đó Mặt Trời đứng yên và các trục hướng về các ngôi sao xa còn tốt hơn nữa. Mặt Trời chuyển động quanh tâm Thiên Hà với gia tốc khoảng \qty{2e-10}{m/s^2}, nhỏ hơn rất nhiều so với mọi thứ mà tập này đo. @fig:frame-accelerations so sánh bốn gia tốc này trên thang lũy thừa của mười.

::: figure fig:frame-accelerations {fig=m1-03-frame-accelerations width=1}
Gia tốc của ba hệ quy chiếu và gia tốc rơi tự do $g$, trên thang lũy thừa của mười. Một điểm trên xích đạo có \qty{0.0339}{m/s^2}. Tâm Trái Đất trên quỹ đạo của nó có \qty{5.93e-3}{m/s^2}. Mặt Trời trên đường đi quanh tâm Thiên Hà có khoảng \qty{2e-10}{m/s^2}.
:::

Bây giờ hãy xem lại dự đoán của bạn cho @fig:predict-cart. Trên đường ray không có ma sát, tốc độ sau cú đẩy là một đường nằm ngang: nó giữ nguyên giá trị mà cú đẩy đã cho. Trên đường ray thật, tốc độ giảm, như trên @fig:opening-cart-tracks. Nếu bạn vẽ một đường giảm về không cho đường ray không ma sát, bạn đã dùng ý tưởng rằng chuyển động cần có lực. Ý tưởng này đã cũ và rất phổ biến, và phần các quan niệm sai ở cuối chương này sẽ quay lại với nó.

Định luật 1 có giới hạn. Nó chỉ đúng trong các hệ quy chiếu quán tính, và trong cơ học Newton mọi hệ quy chiếu quán tính có chung một không gian phẳng và một thời gian. Ở tốc độ gần tốc độ ánh sáng, [thuyết tương đối hẹp]{.idx key="thuyết tương đối!hẹp"} vẫn giữ các hệ quy chiếu quán tính, nhưng đồng hồ của hai hệ như vậy không chạy khớp nhau. Gần một khối lượng lớn, như gần một sao neutron, thuyết tương đối rộng thay các hệ quy chiếu quán tính bằng các hệ quy chiếu rơi tự do (nhóm tập R).

::: check chk:first-law
1. Một đĩa khúc côn cầu trượt trên băng và chậm lại từ \qty{10}{m/s} xuống \qty{9}{m/s} trong \qty{5}{s}. Có hợp lực tác dụng lên nó không? Vật nào tác dụng hợp lực đó?
2. Một hành khách trên xe buýt đang phanh thấy một quả bóng lăn về phía trước trên sàn xe. Hệ quy chiếu của xe buýt có phải là quán tính không? Giải thích bằng định luật 1.
3. Một đoàn tàu chạy với tốc độ không đổi \qty{30}{m/s} trên đường ray thẳng nằm ngang. Một hệ quy chiếu gắn với đoàn tàu là quán tính với cùng độ chính xác như hệ quy chiếu mặt đất. Vì sao?
:::
