---
title: Đốm sáng và laser
source: content/E3-optics/08-coherence/05-coh-speckle.md
source_hash: "96cb9817"
translator: agent
reviewed_by: ""
---

Hãy chiếu bút laser lên bức tường sơn và nhìn vào vết sáng. Vì sao nó lấm tấm hạt? Nó trông như vô số điểm sáng và tối, lấp lánh khi bạn di chuyển đầu. Đèn pin chiếu lên cùng bức tường cho vết sáng đều. Các hạt là vân, và chúng cho thấy ánh sáng laser kết hợp đến mức nào.

## Vì sao vết sáng lấm tấm hạt

Bức tường sơn gồ ghề ở thang một bước sóng. Mỗi mảng nhỏ của vết sáng gửi ánh sáng về phía mắt bạn từ một độ cao hơi khác, nên với pha riêng. Tại mỗi điểm trên màng lưới, ánh sáng của cả vết sáng cộng lại. Tổng là bước đi ngẫu nhiên của nhiều phasor, giống tổng các đoàn sóng ở @sec:coh-wave-trains. Ở một số điểm, các phasor tình cờ cộng thành trường lớn. Ở các điểm khác, chúng gần như triệt tiêu nhau. Kết quả là **đốm sáng lấm tấm**, một hình gồm các hạt sáng và tối (@fig:coh-speckle).

::: figure fig:coh-speckle {fig=e3-08-speckle width=1}
Mô hình mô phỏng đốm sáng, không phải số liệu đo. (a) Độ rọi năng lượng trên màn được chiếu từ một vết tròn gồ ghề, có các mảng mang pha ngẫu nhiên. Độ rọi năng lượng được tính từ tổng các sóng của các mảng. Vạch thước cho thấy kích thước $\lambda z/D$ của @eq:coh-speckle. (b) Tỉ lệ các điểm của màn theo độ rọi năng lượng $I$ chia cho giá trị trung bình $\bar I$, với đường cong $e^{-I/\bar I}$. Điểm tối là phổ biến nhất, và một vài điểm sáng gấp vài lần giá trị trung bình.
:::

Muốn có các hạt, ánh sáng từ mọi phần của vết sáng phải giữ nhịp trong suốt thời gian nhìn. Với đèn, mỗi mảng của tường nhận ánh sáng từ nhiều điểm của đèn, với pha không liên quan đến nhau. Các hạt của tất cả các điểm này rơi vào những chỗ khác nhau và mờ đi, như các vân của nguồn rộng ở @sec:coh-spatial. Ánh sáng của đèn cũng đổi pha sau vài femtô giây. Vì vậy các hạt thay đổi nhanh hơn nhiều so với khả năng theo kịp của mắt. Mắt thấy trung bình của chúng, tức một vết sáng đều.

## Kích thước của hạt

Hai điểm trên màn thấy cùng một hạt khi ánh sáng của cả vết sáng tới cả hai điểm với pha gần như nhau. Đây là bề rộng kết hợp của @eq:coh-width, nhưng nhìn theo chiều ngược lại. Vết sáng rộng $D$ ở khoảng cách $z$ là nguồn có góc $D/z$. Vậy các hạt có kích thước khoảng
$$ w = \frac{\lambda z}{D} . $$ {#eq:coh-speckle}
Vết sáng nhỏ hơn cho hạt lớn hơn, và màn ở xa hơn cũng vậy.

::: example ex:coh-speckle-size (Kích thước hạt đốm sáng ở 2 m)
Bút laser đỏ, \qty{650}{nm}, chiếu một vết rộng \qty{1.0}{mm} lên tờ giấy thô ráp. Màn trắng đặt đối diện tờ giấy, ở cách \qty{2.0}{m}. Tìm kích thước của các hạt trên màn. Sau đó nhìn vết sáng từ khoảng cách \qty{2.0}{m} với đồng tử rộng \qty{3}{mm}. Tìm kích thước của các hạt mà bạn thấy trên tờ giấy.

*Lời giải.* Trên màn, @eq:coh-speckle cho
$$ w = \frac{\qty{650e-9}{m} \times \qty{2.0}{m}}{\qty{1.0e-3}{m}} = \qty{1.3}{mm} . $$
Trong mắt, vai trò đảo ngược. Đồng tử là lỗ mà ánh sáng của vết sáng đi qua, và thể thủy tinh tạo ảnh của tờ giấy. Hai điểm của tờ giấy rơi vào cùng một hạt của ảnh khi chúng gần nhau hơn $\lambda z/D$, với $D$ là đồng tử: $\qty{650e-9}{m} \times \qty{2.0}{m}/\qty{3e-3}{m} = \qty{0.43}{mm}$. Hãy nhìn qua lỗ kim trên tấm bìa, và các hạt to ra.
:::

Các hạt trên màn đứng yên. Các hạt mà bạn thấy di chuyển khi bạn di chuyển đầu, vì chúng được tạo ra trong mắt bạn. Chúng di chuyển cùng chiều với đầu nếu bạn bị viễn thị, và ngược chiều nếu bạn bị cận thị. Khi đó mắt hội tụ ở sau hoặc ở trước bức tường.

## Vì sao ánh sáng laser kết hợp

Trong laser, một sóng đi qua có tần số phù hợp buộc nguyên tử ở trạng thái kích thích phát xạ. Sóng mới có cùng tần số, phương và pha với sóng đã tạo ra nó. Vậy ánh sáng lớn lên như một sóng duy nhất, chứ không như vô số đoàn sóng có pha ngẫu nhiên. Một cặp gương gửi sóng này đi tới đi lui, và chỉ các sóng vừa khít giữa hai gương mới lớn lên.

Chùm tia của laser tốt có một dạng duy nhất theo bề ngang, gọi là một mode ngang. Khi đó cả chùm tia giữ nhịp từ bên này sang bên kia, và bề rộng kết hợp bằng bề rộng chùm tia. Bút laser kết hợp trên toàn bề ngang chùm tia, nên vết sáng trên tường cho thấy đốm sáng. Độ dài kết hợp của nó ngắn, khoảng \qty{0.8}{mm}, vì nó chạy trên vài tần số cùng lúc (@tbl:coh-sources). Laser heli-neon chạy trên một tần số giữ pha qua hàng trăm mét.

Đốm sáng giới hạn nhiều dụng cụ dùng laser. Máy chiếu laser phải làm nhòe đốm sáng, chẳng hạn bằng cách rung màn, nếu không hình ảnh trông lấm tấm hạt. Nhưng đốm sáng cũng là một công cụ. Các hạt của vật gồ ghề dịch chuyển khi vật di chuyển hoặc uốn cong. Máy ảnh theo dõi các hạt này đo được các chuyển động đó.

::: check chk:coh-speckle
1. Laser lục, \qty{532}{nm}, chiếu một vết rộng \qty{2}{mm}. Tìm kích thước của các hạt đốm sáng trên màn ở cách \qty{3}{m}.
2. Đèn pin không cho đốm sáng trên tường. Nêu hai lí do.
3. Các hạt thay đổi thế nào khi bạn dời màn ra xa hơn?
:::
