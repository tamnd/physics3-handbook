---
title: Hai cây cầu
source: content/M2-oscillations-and-waves/03-resonance/01-rsn-bridges.md
source_hash: "d7573ba9"
translator: agent
reviewed_by: ""
---

Trước khi tìm nguyên nhân, ta tập hợp những gì người ta đã thấy và đã đo trên hai cây cầu. Mỗi cây cầu chuyển động mạnh hơn hẳn điều mà người thiết kế đã dự tính. Và ở mỗi cây cầu, chuyển động xảy ra ở một trong các tần số riêng của nó.

## Cầu Thiên niên kỉ

[Cầu Thiên niên kỉ]{.idx} ở London là một cầu đi bộ bắc qua sông Thames, một cầu treo thấp với ba nhịp dài 81, 144 và 108 m và mặt cầu rộng 4 m [@dallard2001]. Cầu được khánh thành ngày 10 tháng 6 năm 2000. Trong ngày hôm đó có từ 80 000 tới 100 000 người đi qua cầu, với tới 2000 người cùng lúc trên mặt cầu. Mặt cầu đung đưa sang hai bên, chủ yếu ở nhịp phía nam với tần số khoảng 0,8 Hz, và ở nhịp giữa với tần số hơi dưới 0,5 Hz và 1,0 Hz. Các kĩ sư ước lượng bằng mắt gia tốc ngang lớn nhất là 200 tới 250 mili-g, tức là 2,0 tới $\qty{2.5}{m/s^2}$. Ở mức đó, nhiều người đi bộ không thể đi thẳng và phải bám vào lan can. Không thấy chuyển động thẳng đứng nào lớn.

Sự đung đưa không diễn ra liên tục. Nó mạnh dần khi có nhiều người trên một nhịp, và yếu đi khi đám đông thưa bớt hay dừng bước. Vào Chủ nhật ngày 11 tháng 6, ít người được lên cầu hơn, và sự đung đưa hiếm khi xảy ra hơn hẳn. Ngày 12 tháng 6, cây cầu bị đóng lại để tìm nguyên nhân.

Mặt cầu dịch chuyển bao xa? Một sự đung đưa $x = X\cos\omega t$ có gia tốc $-\omega^2X\cos\omega t$, nên gia tốc lớn nhất của nó là $\omega^2X$. Ở nhịp phía nam, với $f = \qty{0.8}{Hz}$, một gia tốc $\qty{2.0}{m/s^2}$ có nghĩa là
$$ X = \frac{a}{(2\pi f)^2} = \frac{\qty{2.0}{m/s^2}}{(2\pi \times \qty{0.8}{Hz})^2} = \qty{8}{cm} . $$
Đung đưa 8 cm về mỗi bên không nguy hiểm cho thép của cây cầu, nhưng là rất nhiều đối với một người đang cố bước đi trên đó.

Các kĩ sư đo sự tắt dần của các mode ngang và tìm được 0,6 tới 0,8 % của độ tắt dần tới hạn [@dallard2001]. Theo ngôn ngữ của Chương 2, tỉ số $b/b_\mathrm{c} = \gamma/2\omega_0$ vào khoảng 0,007, nên $Q = \omega_0/\gamma \approx 70$. Một mặt cầu như vậy, một khi bị đẩy, sẽ đung đưa khoảng 70 chu kì trước khi năng lượng của nó chỉ còn $e^{-2\pi}$ giá trị ban đầu. Đó là sự tắt dần yếu, điển hình cho một kết cấu thép.

Cái gì đã đẩy nó? Ở mỗi bước, người đi bộ đẩy mặt đất xuống dưới và cũng đẩy nhẹ sang bên: sang trái với chân trái và sang phải với chân phải. Lực đẩy thẳng đứng lặp lại một lần mỗi bước, gần 2,0 Hz với một bước đi bình thường. Lực đẩy ngang chỉ lặp lại một lần sau hai bước, nên tần số của nó bằng một nửa nhịp bước, gần 1 Hz [@dallard2001]. @fig:rsn-bridge-frequencies đặt các con số này trên cùng một trục. Lực đẩy ngang của người đi bộ nằm gần các mode 0,8 Hz và 1,0 Hz, nhưng xa mode thứ nhất của nhịp giữa ở 0,48 Hz, mode cũng đã đung đưa.

::: figure fig:rsn-bridge-frequencies {fig=m2-03-bridge-frequencies width=1}
Các tần số của hai cây cầu và của các lực tác dụng lên chúng. Trên: các mode ngang của cầu Thiên niên kỉ đã đung đưa vào tháng 6 năm 2000, và các lực đẩy của người đi bộ, theo phương ngang gần 1 Hz và theo phương thẳng đứng gần 2 Hz. Các kĩ sư thấy rằng mọi cây cầu có một mode ngang dưới khoảng 1,3 Hz đều có thể đung đưa theo cách này [@dallard2001]. Chấm đặc là tần số của một cây cầu, và chấm rỗng là tần số của một lực đẩy. Dưới: cầu Tacoma Narrows ngày 7 tháng 11 năm 1940. Buổi sáng, nó chuyển động lên xuống ở 0,60 Hz rồi xoắn ở 0,23 Hz và 0,20 Hz [@fuller2000]. Gió của buổi sáng đó tách xoáy khỏi mặt cầu ở khoảng 1 Hz [@billah1991].
:::

## Cầu Tacoma Narrows

[Cầu Tacoma Narrows]{.idx key="cầu Tacoma Narrows"} là một cầu treo có nhịp chính dài 2800 foot (853 m), và chỉ rộng 39 foot (11,9 m). Nó được làm cứng bằng các dầm bản đặc cao 8 foot (2,4 m) dọc theo hai mép [@fuller2000]. Cầu được thông xe ngày 1 tháng 7 năm 1940. Ngay từ đầu, mặt cầu đã nhấp nhô thành sóng, nên được đặt biệt danh là [Galloping Gertie]{.idx}. Cho tới tháng 11, người ta chỉ thấy các chuyển động thẳng đứng, với 0 tới 8 nút giữa hai tháp. Chuyển động thường gặp nhất không có nút và lặp lại 8 lần một phút, với tới 2 foot giữa điểm cao nhất và thấp nhất. Chuyển động mạnh hay yếu không theo sức gió. Có lúc mặt cầu dịch chuyển vài foot trong gió 3 hay 4 dặm một giờ, có lúc lại đứng yên trong gió 35 dặm một giờ.

Sáng ngày 7 tháng 11 năm 1940, gió thổi ở 40 tới 45 dặm một giờ (64 tới 72 km/h), mạnh hơn mọi cơn gió mà cây cầu đã gặp. Lúc 9 giờ 30, nhịp chính chuyển động lên xuống thành tám hay chín đoạn, ở 36 dao động một phút (0,60 Hz), với khoảng 3 foot giữa điểm cao nhất và điểm thấp nhất. Khoảng 10 giờ, chuyển động đột ngột thay đổi. Nhịp cầu bắt đầu xoắn quanh đường trục giữa, thành hai đoạn với một nút ở giữa nhịp, ở 14 rồi 12 lần xoắn một phút (0,23 và 0,20 Hz). Chỉ trong vài phút, góc xoắn tăng lên 35° về mỗi phía, tới mức từ một đầu cầu có thể thấy mặt đường ở một bên và mặt dưới của nó ở bên kia. Nhịp chính bị vỡ ngay sau 11 giờ.

Một luồng gió đều đẩy mặt cầu, nhưng mặt cầu lại xoắn ở một tần số của riêng nó. Lúc đầu, các kĩ sư thời đó đổ lỗi cho các [xoáy]{.idx key="tách xoáy"} mà gió tách ra khỏi một vật thành một dãy đều đặn, luân phiên từ phía trên và phía dưới của nó. Đó là một lực biến thiên tuần hoàn. Nhưng [Billah]{.idx key="Billah, K. Yusuf"} và [Scanlan]{.idx key="Scanlan, Robert H."} ước lượng rằng gió của buổi sáng đó tách xoáy khỏi mặt cầu ở khoảng 1 Hz, gấp năm lần tần số xoắn [@billah1991].

## Các câu hỏi

Hai cây cầu đặt ra những câu hỏi mà một dao động tử duy nhất có thể trả lời.

1. Khi một lực biến thiên ở đúng tần số riêng của một dao động tử, chuyển động lớn tới đâu? Cái gì đặt ra giới hạn?
2. Lực phải có tần số gần tần số riêng tới mức nào? Lực đẩy của người đi bộ gần 1 Hz thì xa 0,48 Hz. Nó có gần 0,8 Hz không?
3. Sau khi lực bắt đầu tác dụng, chuyển động cần bao lâu để lớn lên?
4. Điều gì xảy ra nếu lực phụ thuộc vào chính chuyển động, như có thể xảy ra với lực đẩy của một người đi bộ trên mặt cầu đang đung đưa, hay với lực của gió lên một mặt cầu đang xoắn?

Từ @sec:rsn-driven tới @sec:rsn-transients trả lời ba câu hỏi đầu cho một vật gắn lò xo chịu lực cản. Câu hỏi thứ tư cần thêm một ý tưởng, và ta sẽ quay lại với cả hai cây cầu khi đã có đủ công cụ.

::: check chk:rsn-bridges
1. Một mặt cầu đung đưa ngang ở 0,49 Hz với gia tốc lớn nhất $\qty{1.0}{m/s^2}$. Nó dịch chuyển bao xa về mỗi bên?
2. Một người đi bộ bước 1,8 bước mỗi giây. Lực đẩy ngang lặp lại với tần số nào?
3. Độ tắt dần của một mode bằng 0,7 % độ tắt dần tới hạn. Tìm $Q$, và số chu kì sau đó biên độ của một dao động tự do giảm đi $e$ lần.
:::
