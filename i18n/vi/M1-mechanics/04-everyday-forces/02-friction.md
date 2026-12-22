---
title: Lực ma sát
source: content/M1-mechanics/04-everyday-forces/02-friction.md
source_hash: "a78eb371"
translator: agent:m1ch04
reviewed_by: ""
---

Hãy đẩy một cái thùng nặng trên sàn. Lúc đầu không có gì xảy ra: bạn đẩy mạnh dần, và thùng vẫn nằm yên. Rồi nó nhúc nhích, và khi đã chuyển động, chỉ cần đẩy nhẹ hơn là nó tiếp tục chuyển động. Sàn tác dụng một lực dọc theo bề mặt, lực này tăng theo lực đẩy của bạn, đạt một giá trị lớn nhất, rồi giảm xuống. Đó là lực ma sát. Mục này đưa ra một mô hình của lực ma sát, giải thích vì sao mô hình đúng, và chỉ ra chỗ nó sai.

## Ma sát nghỉ và ma sát trượt

Chọn trục $x$ dọc theo sàn, và đẩy thùng bằng một lực nằm ngang $\mathbf{F}$. Khi thùng còn nằm yên, hợp lực tác dụng lên nó bằng không. Vậy sàn kéo ngược thùng lại bằng một lực $\mathbf{F}_f$ có cùng độ lớn với lực đẩy của bạn. Đây là lực ma sát nghỉ: nó xuất hiện giữa hai bề mặt không trượt lên nhau. Giống phản lực pháp tuyến, nó không có công thức riêng. Nó nhận giá trị vừa đủ để hai bề mặt không trượt, cho tới một giới hạn.

@fig:friction-vs-push cho lực ma sát lên một cái thùng trọng lượng 20 N theo lực đẩy. Lực ma sát đi theo đường $F_f = F$ cho tới 10 N. Khi lực đẩy vượt quá giá trị đó, thùng trượt, và lực ma sát giảm ngay xuống 7 N. Nó giữ ở 7 N dù lực đẩy bằng bao nhiêu: lực đẩy lớn hơn cho thùng gia tốc lớn hơn, chứ không cho lực ma sát lớn hơn.

::: figure fig:friction-vs-push {fig=m1-04-friction-vs-push width=1.0 interactive=friction-vs-push}
(a) Bốn lực tác dụng lên một cái thùng trên sàn nằm ngang: lực đẩy $\mathbf{F}$, lực ma sát $\mathbf{F}_f$, trọng lượng và phản lực pháp tuyến. (b) Lực ma sát theo lực đẩy, với một cái thùng trọng lượng 20 N, $\mu_s = 0{,}50$ và $\mu_k = 0{,}35$. Khi thùng nằm yên, lực ma sát nghỉ bằng lực đẩy, cho tới $\mu_s F_N = \qty{10}{N}$. Sau đó thùng trượt, và lực ma sát trượt giữ ở $\mu_k F_N = \qty{7}{N}$. Trong hình động, bạn tăng lực đẩy và quan sát lực ma sát đi theo nó.
:::

Các phép đo trên nhiều cặp bề mặt khô cho thấy lực ma sát nghỉ lớn nhất và lực ma sát trượt đều gần như tỉ lệ với phản lực pháp tuyến. Chúng phụ thuộc vào hai vật liệu và tình trạng bề mặt của chúng, nhưng không phụ thuộc vào diện tích tiếp xúc, và ở gần đúng bậc nhất thì cũng không phụ thuộc vào tốc độ trượt. Từ các sự kiện này ta lập được một mô hình.

::: model mod:dry-friction (Ma sát khô) {lean="none: an empirical model of dry friction; the evidence is the tilt lab lab:friction-tilt"}
Giả thiết: hai bề mặt rắn, khô ép lên nhau với phản lực pháp tuyến $F_N$; vật liệu không thay đổi khi trượt.

**Lực ma sát nghỉ** xuất hiện khi hai bề mặt không trượt lên nhau. Nó có phương dọc theo bề mặt, ngược chiều với sự trượt sẽ xảy ra nếu không có nó, và độ lớn của nó có thể nhận mọi giá trị cho tới một giới hạn:
$$ F_{f,s} \le \mu_s F_N. $$ {#eq:static-friction}
**Lực ma sát trượt** xuất hiện khi hai bề mặt trượt lên nhau. Nó có phương dọc theo bề mặt, ngược chiều với vận tốc trượt, và có độ lớn
$$ F_{f,k} = \mu_k F_N. $$ {#eq:kinetic-friction}
Các **hệ số ma sát** $\mu_s$ (nghỉ) và $\mu_k$ (trượt) là các số không thứ nguyên, phụ thuộc vào cặp bề mặt. Thường thì $\mu_k < \mu_s$.
:::

Hãy để ý chữ "cho tới" trong @eq:static-friction. Phương trình không nói rằng $F_{f,s} = \mu_s F_N$. Điều đó chỉ đúng ở thời điểm ngay trước khi vật bắt đầu trượt. Một quyển sách nằm yên trên mặt bàn nằm ngang không chịu lực ma sát nào cả, dù $\mu_s$ bằng bao nhiêu, vì không có gì làm nó trượt.

Hãy để ý cả chiều của lực. Lực ma sát chống lại sự trượt giữa hai bề mặt, chứ không chống lại chuyển động của vật. Khi bạn đi bộ, bàn chân đẩy sàn về phía sau, và lực ma sát nghỉ của sàn đẩy bàn chân về phía trước. Khi một xe tải tăng tốc, lực ma sát của sàn thùng xe đẩy một cái hộp trên đó về phía trước, cùng chiều chuyển động của hộp. Các quan niệm sai ở Mục 4.9 quay lại điểm này.

Các hệ số phụ thuộc vào cả hai bề mặt và tình trạng của chúng. Bụi, nước, dầu hay một lớp đánh bóng mới có thể làm chúng thay đổi gấp 2 lần hoặc hơn. Vì vậy bạn không thể tra $\mu_s$ giữa đôi giày của bạn và sàn bếp nhà bạn trong một bảng số liệu. Bạn phải đo nó, như trong @lab:friction-tilt.

## Vì sao diện tích không quan trọng

Theo mô hình, một viên gạch chịu cùng lực ma sát khi nằm trên mặt rộng và khi nằm trên mặt hẹp, như trên @fig:friction-area. Thoạt nghe điều này có vẻ lạ. Mặt rộng hơn có nhiều bề mặt tiếp xúc hơn, vậy sao độ bám không lớn hơn?

::: figure fig:friction-area {fig=m1-04-friction-area width=1.0}
Một viên gạch trọng lượng 20 N được kéo với tốc độ không đổi trên một tấm ván, với $\mu_k = 0{,}35$. (a) Nằm trên mặt rộng. (b) Nằm trên mặt hẹp. Lực kế lò xo chỉ 7,0 N cả hai lần: lực ma sát không phụ thuộc vào diện tích tiếp xúc.
:::

Câu trả lời là diện tích bạn nhìn thấy không phải diện tích thực sự tiếp xúc. Vào những năm 1940, [Bowden và Tabor]{.idx} đã chỉ ra rằng một bề mặt trông phẳng thực ra lại nhám ở thang micrômét [@bowden2001]. Hai bề mặt như vậy chỉ chạm nhau ở đỉnh của những chỗ gồ cao nhất, như trên @fig:rough-contact. [Diện tích tiếp xúc thực]{.idx key="diện tích tiếp xúc thực"} chỉ là một phần nhỏ của diện tích nhìn thấy, thường nhỏ hơn nhiều so với 1 phần trăm.

::: figure fig:rough-contact {fig=m1-04-rough-contact width=1.0}
(a) Một khối gỗ trên mặt bàn. (b) Mặt tiếp xúc dưới kính hiển vi, với độ cao được vẽ phóng to. Hai bề mặt chỉ chạm nhau ở vài điểm, và ở mọi chỗ khác giữa chúng là khe hở. Hình là hình vẽ minh họa, không phải một mặt cắt đo được.
:::

Tại mỗi điểm tiếp xúc, áp suất lớn đến mức đỉnh các chỗ gồ bị dẹt xuống cho tới khi mỗi điểm đỡ được phần tải của nó. Tải gấp đôi làm các đỉnh dẹt xuống cho tới khi diện tích tiếp xúc thực lớn gấp đôi. Trên mặt hẹp của viên gạch, mỗi điểm chịu tải lớn hơn và rộng ra, nhưng số điểm ít hơn, nên diện tích tiếp xúc thực vẫn như cũ. Lực ma sát là lực cần để cắt đứt các điểm tiếp xúc này, nên nó tỉ lệ với diện tích tiếp xúc thực, và qua đó tỉ lệ với tải. Nó không phụ thuộc vào diện tích nhìn thấy. Hình ảnh này giải thích cả hai sự kiện của mô hình: lực ma sát tỉ lệ với $F_N$, và không phụ thuộc vào diện tích biểu kiến.

## Góc nghỉ

Đổ cát khô xuống sàn. Cát tạo thành một hình nón, và sườn nón luôn hợp với sàn một góc gần như không đổi, đó là góc nghỉ của cát. Nếu bạn đổ thêm cát, hình nón lớn lên nhưng góc vẫn giữ nguyên, như trên @fig:repose-angle.

::: figure fig:repose-angle {fig=m1-04-repose-angle width=0.8}
(a) Một đống cát khô đứng ở góc nghỉ $\theta_r$ của nó. (b) Giản đồ lực của một hạt cát trên mặt đống cát, ở giới hạn của lực ma sát nghỉ.
:::

Một hạt cát trên sườn đống cát, @fig:repose-angle, chịu ba lực: trọng lượng, phản lực pháp tuyến và lực ma sát nghỉ dọc theo sườn dốc. Mục 4.3 phân tích trọng lượng thành thành phần dọc theo mặt dốc và thành phần vuông góc với mặt dốc: $mg\sin\theta$ và $mg\cos\theta$. Hạt cát nằm yên khi $mg\sin\theta \le \mu_s\,mg\cos\theta$. Ở độ dốc lớn nhất mà hạt cát còn đứng được, hai vế bằng nhau, và khối lượng $m$ cùng với $g$ triệt tiêu.

::: definition def:angle-of-repose (Góc nghỉ)
**Góc nghỉ** $\theta_r$ của một vật trên một bề mặt là góc nghiêng lớn nhất của bề mặt mà vật vẫn còn nằm yên. Trong mô hình [ma sát khô]{.idx key="ma sát!khô"},
$$ \tan\theta_r = \mu_s. $$ {#eq:repose}
:::

Từ đây ta có một cách đo trực tiếp $\mu_s$: nghiêng một bề mặt cho tới khi vật trượt, rồi lấy tang của góc nghiêng. Quyển sách trên @fig:opening-book-on-slope trượt ở 22°, nên $\mu_s = \tan 22° = 0{,}40$ giữa quyển sách và tấm ván đó.

::: example ex:phone-on-book (Khi nào điện thoại trượt khỏi quyển sách)
Một điện thoại nằm trên bìa một quyển sách, và $\mu_s = 0{,}35$ giữa điện thoại và bìa sách. Bạn nâng chậm một cạnh của quyển sách. Ở góc nào thì điện thoại bắt đầu trượt? Kết quả có thay đổi với một điện thoại có khối lượng gấp đôi không?

@fig:ex-phone-on-book cho giản đồ lực. Chọn trục $x$ hướng xuống dọc theo bìa sách và trục $y$ vuông góc với bìa. Khi điện thoại còn nằm yên, các lực theo mỗi trục cân bằng nhau:
$$ F_N = mg\cos\theta, \qquad F_{f,s} = mg\sin\theta. $$
Lực ma sát nghỉ giữ được điện thoại khi $F_{f,s} \le \mu_s F_N$, tức là khi $\tan\theta \le \mu_s$. Vậy điện thoại bắt đầu trượt ở
$$ \theta = \arctan 0.35 = 19.3°. $$
Khối lượng triệt tiêu. Một điện thoại có khối lượng gấp đôi thì có trọng lượng gấp đôi, nhưng phản lực pháp tuyến và lực ma sát lớn nhất cũng gấp đôi. Nó trượt ở cùng một góc.
:::

::: figure fig:ex-phone-on-book {fig=m1-04-ex-phone-on-book width=0.8}
@ex:phone-on-book. (a) Một điện thoại trên bìa một quyển sách nghiêng góc $\theta$. (b) Giản đồ lực của điện thoại, với trục $x$ hướng xuống dọc theo bìa sách và trục $y$ vuông góc với bìa.
:::

## Khi nào mô hình sai

Mô hình ma sát khô là một mô tả ban đầu tốt cho kim loại, gỗ, đá, nhựa và giấy ở trạng thái khô. Ngay cả với chúng, các hệ số cũng không phải là hằng số chính xác. Với nhiều vật liệu, $\mu_k$ thay đổi ở chữ số thập phân thứ hai khi tốc độ thay đổi mười lần, và $\mu_s$ tăng chậm theo thời gian hai bề mặt nằm yên tiếp xúc với nhau [@persson2000]. Mô hình hoàn toàn sai trong một số trường hợp quan trọng trong đời sống và trong kĩ thuật.

- *Cao su.* Lốp xe hay đế giày đều mềm. Cao su chảy vào các chỗ gồ ghề của mặt đường, và lực ma sát của nó tăng theo diện tích tiếp xúc, thay đổi theo tốc độ và nhiệt độ. Vì lí do này mà xe đua dùng lốp rộng. Cao su có hệ số ma sát lớn hơn 1 là chuyện bình thường.
- *[Dính và trượt]{.idx key="dính và trượt"}.* Với nhiều cặp bề mặt, lực ma sát trượt ở tốc độ nhỏ lớn hơn ở tốc độ lớn. Khi đó sự trượt không êm: hai bề mặt dính lại, trượt đi, rồi lại dính. Vĩ kéo trên dây đàn violin, cánh cửa kêu cót két và viên phấn rít trên bảng đều hoạt động theo cách này. Cũng hiện tượng dính và trượt ấy, ở quy mô một đứt gãy trong vỏ Trái Đất, gây ra động đất.
- *[Chất bôi trơn]{.idx key="chất bôi trơn"}.* Một lớp dầu hay nước ngăn cách hai bề mặt. Khi đó lực ma sát phụ thuộc vào tốc độ và độ nhớt của lớp chất lỏng nhiều hơn là vào $F_N$. Nước đá gần điểm nóng chảy trơn vì được phủ một lớp mỏng nước hoặc phân tử lỏng lẻo; các nhà vật lí vẫn đang nghiên cứu lớp này hình thành như thế nào.
- *Bề mặt sạch trong chân không.* Hai miếng kim loại cùng loại, sạch, đặt trong chân không có thể hàn dính vào nhau ở chỗ chúng chạm nhau, và $\mu$ có thể lớn hơn 1 rất nhiều.

Trong mỗi trường hợp, lực vẫn có phương dọc theo bề mặt và ngược chiều với sự trượt, nhưng các quy tắc đơn giản @eq:static-friction và @eq:kinetic-friction không còn cho đúng độ lớn của nó.

::: check chk:friction
1. Một cái thùng 20 kg nằm yên trên sàn nằm ngang, với $\mu_s = 0{,}50$ và $\mu_k = 0{,}40$. Bạn đẩy nó theo phương ngang với lực 60 N. Thùng có chuyển động không? Lực ma sát lên nó bằng bao nhiêu?
2. Bạn đẩy cũng cái thùng đó với lực 120 N. Tìm lực ma sát và gia tốc.
3. Một đồng xu trên quyển sách bắt đầu trượt khi quyển sách nghiêng 17°. Hệ số $\mu_s$ giữa đồng xu và quyển sách bằng bao nhiêu?
4. Một ô tô tăng tốc từ trạng thái nghỉ trên đường nằm ngang. Lực ma sát của mặt đường lên các bánh xe chủ động hướng về phía nào? Ô tô chuyển động về phía nào?
:::
