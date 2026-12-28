---
title: Tìm khối tâm
source: content/S15-energy-momentum-and-rotation/08-centre-of-mass-motion/01-cmo-finding.md
source_hash: "f5086e2a"
translator: agent
reviewed_by: ""
---

Hãy thử đặt cây búa thăng bằng trên một ngón tay. Nếu ngón tay ở dưới điểm giữa cán búa, búa sẽ nghiêng về phía đầu búa nặng. Búa chỉ cân bằng khi ngón tay ở gần đầu búa, nơi tập trung phần lớn khối lượng. Mục này biến ý tưởng đó thành một con số.

## Hai vật nặng trên một thanh

Gắn hai vật nặng nhỏ lên một thanh nhẹ, @fig:cmo-two-masses. Thanh nhẹ nghĩa là khối lượng của thanh nhỏ so với hai vật, nên ta bỏ qua nó. Chọn gốc tọa độ O và chiều dương dọc theo thanh. Vật $m_1$ ở vị trí $x_1$, còn vật $m_2$ ở vị trí $x_2$. Hãy tính mỗi vị trí với trọng số bằng khối lượng của vật đặt ở đó: khi đó vị trí trung bình là trung bình có trọng số (math3:S13, Chương 3). Vị trí trung bình này là **khối tâm** [@ling2016, Section 9.6]. Với số vật bất kì nằm trên một đường thẳng,
$$ x_\text{cm} = \frac{m_1 x_1 + m_2 x_2 + \dots}{m_1 + m_2 + \dots} . $$ {#eq:cmo-line}
Tổng ở mẫu số là tổng khối lượng $M$.

::: figure fig:cmo-two-masses {fig=s15-08-two-masses width=0.8 interactive=cmo-two-masses}
Vật 1,0 kg ở 0,20 m và vật 3,0 kg ở 1,00 m trên một thanh nhẹ. Khối tâm của hai vật ở 0,80 m.
:::

Ở @fig:cmo-two-masses, $m_1 = \qty{1.0}{kg}$ ở $x_1 = \qty{0.20}{m}$, còn $m_2 = \qty{3.0}{kg}$ ở $x_2 = \qty{1.00}{m}$. Khi đó
$$ x_\text{cm} = \frac{\qty{1.0}{kg} \times \qty{0.20}{m} + \qty{3.0}{kg} \times \qty{1.00}{m}}{\qty{4.0}{kg}} = \qty{0.80}{m} . $$
Khối tâm cách vật nhỏ \qty{0.60}{m} và cách vật lớn \qty{0.20}{m}. Các khoảng cách tỉ lệ nghịch với khối lượng: khối lượng gấp ba thì khoảng cách chỉ bằng một phần ba. Trong hình động, bạn có thể dịch chuyển các vật và đổi khối lượng của chúng, rồi xem khối tâm di chuyển.

Thanh nhẹ cân bằng trên ngón tay đặt ngay dưới khối tâm, nên điểm cân bằng là một cách để tìm khối tâm. Chương 9 giải thích vì sao, bằng tác dụng làm quay của lực.

::: example ex:cmo-seesaw (Bập bênh)
Hai em bé \qty{30}{kg} và \qty{40}{kg} ngồi cách nhau \qty{3.5}{m} trên một tấm ván nhẹ, @fig:cmo-seesaw. Phải đặt điểm tựa ở đâu để bập bênh cân bằng? Đặt gốc tọa độ ở em nhẹ hơn, chiều dương hướng về phía em nặng hơn.

Dữ kiện: $m_1 = \qty{30}{kg}$ ở $x_1 = 0$; $m_2 = \qty{40}{kg}$ ở $x_2 = \qty{3.5}{m}$.

Ước lượng: hai khối lượng gần bằng nhau, nên điểm cần tìm nằm quá điểm giữa một chút, về phía em nặng hơn.

*Điểm cân bằng.* Điểm tựa phải nằm dưới khối tâm. Theo @eq:cmo-line,
$$ x_\text{cm} = \frac{\qty{30}{kg} \times 0 + \qty{40}{kg} \times \qty{3.5}{m}}{\qty{70}{kg}} = \frac{\qty{140}{kg m}}{\qty{70}{kg}} = \qty{2.0}{m} . $$
Điểm tựa cách em nhẹ hơn \qty{2.0}{m} và cách em nặng hơn \qty{1.5}{m}.

Đơn vị: $\mathrm{kg\,m} \div \mathrm{kg} = \mathrm{m}$.

Kiểm tra: $\qty{30}{kg} \times \qty{2.0}{m} = \qty{60}{kg m}$ và $\qty{40}{kg} \times \qty{1.5}{m} = \qty{60}{kg m}$, đúng như tỉ lệ nghịch cho biết. Nếu hai khối lượng bằng nhau, điểm tựa sẽ ở chính giữa, tại \qty{1.75}{m}. Tấm ván \qty{10}{kg} được tính như khối lượng đặt ở điểm giữa ván, và làm điểm tựa dời \qty{3}{cm} về phía điểm giữa.
:::

::: figure fig:cmo-seesaw {fig=s15-08-seesaw width=0.9}
Hai em bé 30 kg và 40 kg ngồi trên một tấm ván nhẹ, cách nhau 3,5 m. Điểm tựa nằm dưới khối tâm của hai em.
:::

Quy tắc này cũng đúng cho các vật không chạm vào nhau. Trái Đất và Mặt Trăng hút nhau, và cả hai cùng quay quanh khối tâm của chúng, mỗi tháng một vòng.

::: example ex:cmo-earth-moon (Trái Đất và Mặt Trăng)
Tìm khối tâm của Trái Đất và Mặt Trăng, @fig:cmo-earth-moon. Đặt gốc tọa độ ở tâm Trái Đất, chiều dương hướng về phía Mặt Trăng.

Dữ kiện [@williams2024]: Trái Đất, $m_1 = \qty{5.97e24}{kg}$ ở $x_1 = 0$; Mặt Trăng, $m_2 = \qty{7.35e22}{kg}$ ở khoảng cách trung bình $x_2 = d = \qty{3.844e8}{m}$.

Ước lượng: khối lượng Mặt Trăng chỉ bằng khoảng một phần tám mươi khối lượng Trái Đất. Vậy khối tâm cách tâm Trái Đất khoảng $d/80 = \qty{4.8e6}{m}$.

*Khối tâm.* Theo @eq:cmo-line,
$$ x_\text{cm} = \frac{m_2 d}{m_1 + m_2} = \frac{\qty{7.35e22}{kg} \times \qty{3.844e8}{m}}{\qty{6.04e24}{kg}} = \qty{4.675e6}{m} , $$
tức khoảng \qty{4700}{km}. Bán kính Trái Đất là \const{R_E_mean}, nên khối tâm nằm bên trong Trái Đất, sâu khoảng \qty{1700}{km} dưới mặt đất.

Đơn vị: $\mathrm{kg} \times \mathrm{m} \div \mathrm{kg} = \mathrm{m}$.

Kiểm tra: khối lượng Trái Đất gấp 81 lần khối lượng Mặt Trăng. Vậy khoảng cách từ Mặt Trăng tới khối tâm gấp 81 lần khoảng cách từ tâm Trái Đất tới khối tâm. Nếu không có Mặt Trăng, khối tâm chính là tâm Trái Đất.
:::

::: figure fig:cmo-earth-moon {fig=s15-08-earth-moon width=0.9}
Trái Đất và Mặt Trăng, không theo tỉ lệ, với gốc tọa độ ở tâm Trái Đất. Khối tâm của chúng nằm bên trong Trái Đất.
:::

## Hình dạng và tính đối xứng

Một vật rắn gồm vô số mẩu khối lượng nhỏ, nhưng tính đối xứng thường cho ngay đáp án. Xét vật đồng chất, tức làm bằng cùng một chất ở mọi chỗ, có tâm đối xứng. Đặt gốc tọa độ ở tâm đó. Mỗi mẩu ở $x$ có một mẩu cùng khối lượng ở $-x$, nên tử số của @eq:cmo-line có tổng bằng không. Vậy thanh, hình chữ nhật hay đĩa tròn đồng chất có khối tâm ở chính giữa.

Khối tâm của chiếc vòng tròn đồng chất ở đâu? Theo tính đối xứng, khối tâm ở chính giữa lỗ, nơi hoàn toàn không có khối lượng [@ling2016, Section 9.6]. Chiếc móc áo bằng dây thép uốn cong, chiếc boomerang và hình chữ L cũng có khối tâm nằm ngoài phần vật chất. Khối tâm không nhất thiết nằm trong vật.

Khối tâm của hình phẳng có hai tọa độ. Chọn trục x và trục y, rồi lấy trung bình có trọng số cho từng tọa độ. @eq:cmo-line cho $x_\text{cm}$, và
$$ y_\text{cm} = \frac{m_1 y_1 + m_2 y_2 + \dots}{m_1 + m_2 + \dots} . $$ {#eq:cmo-plane}
Hình ghép từ các hình chữ nhật thì cắt ra thành từng hình chữ nhật. Theo tính đối xứng, mỗi hình chữ nhật được tính như khối lượng của nó đặt ở tâm hình.

::: example ex:cmo-l-shape (Tấm bìa chữ L)
Tấm bìa đồng chất có hình chữ L, hai cánh dài \qty{20}{cm} và rộng \qty{4}{cm}, @fig:cmo-l-shape (a). Tìm khối tâm của tấm bìa. Đặt gốc tọa độ ở góc ngoài, trục x dọc theo chân và trục y dọc theo phần đứng.

Dữ kiện: hình chữ nhật A là phần đứng, có diện tích \qty{80}{cm^2} và tâm ở (2; 10) cm. Hình chữ nhật B là phần còn lại của chân, có diện tích \qty{64}{cm^2} và tâm ở (12; 2) cm.

Ước lượng: chữ L đối xứng qua đường thẳng $y = x$, nên khối tâm nằm trên đường này. Khối tâm gần A hơn, vì A có nhiều bìa hơn.

*Khối tâm.* Tấm bìa đồng chất, nên khối lượng mỗi phần bằng diện tích nhân với một thừa số chung. Thừa số này bị triệt tiêu. Vậy có thể dùng diện tích thay cho khối lượng:
$$ x_\text{cm} = \frac{\qty{80}{cm^2} \times \qty{2}{cm} + \qty{64}{cm^2} \times \qty{12}{cm}}{\qty{144}{cm^2}} = \qty{6.44}{cm} . $$
@eq:cmo-plane với các tọa độ y là 10 cm và 2 cm cho cùng kết quả, nên khối tâm ở (6,4; 6,4) cm. Hai cánh chỉ rộng \qty{4}{cm}, nên điểm này nằm ngoài tấm bìa.

Đơn vị: $\mathrm{cm^2} \times \mathrm{cm} \div \mathrm{cm^2} = \mathrm{cm}$.

Kiểm tra: chia chữ L theo cách khác. Toàn bộ chân \qty{80}{cm^2} ở (10; 2) cm và phần đứng \qty{64}{cm^2} ở (2; 12) cm cho cùng kết quả. Nếu không có hình chữ nhật B, khối tâm sẽ là tâm của A.
:::

Bạn có thể kiểm tra kết quả này bằng tấm bìa và dây dọi, tức sợi chỉ buộc một vật nặng nhỏ. Treo tấm bìa vào một đinh ghim cắm qua một góc, sao cho bìa quay tự do. Tấm bìa đứng yên khi khối tâm nằm ngay dưới đinh ghim, @fig:cmo-l-shape (b). Kẻ một đường dọc theo sợi chỉ, rồi treo tấm bìa ở góc thứ hai và kẻ thêm một đường. Khối tâm là giao điểm của hai đường. Với chữ L, trước hết hãy dán một dải giấy ngang qua khoảng trống.

::: figure fig:cmo-l-shape {fig=s15-08-l-shape width=0.9}
(a) Tấm bìa chữ L chia thành hai hình chữ nhật A và B, với tâm của mỗi hình. Khối tâm của chữ L nằm ngoài tấm bìa. (b) Tấm bìa treo vào đinh ghim, và dây dọi đi qua khối tâm.
:::

::: check chk:cmo-finding
1. Một thanh nhẹ giữ quả cầu \qty{2.0}{kg} ở $x = 0$ và quả cầu \qty{0.50}{kg} ở $x = \qty{1.0}{m}$. Tìm $x_\text{cm}$.
2. Hai vật \qty{1.0}{kg} đặt ở (0; 0) m và (0,40; 0) m, còn vật \qty{2.0}{kg} đặt ở (0,20; 0,30) m. Tìm khối tâm của ba vật.
3. Một bạn nói rằng khối tâm của một vật luôn nằm bên trong vật. Hãy nêu hai vật cho thấy điều đó sai.
4. Khối tâm của hai vật A và B cách A \qty{0.30}{m} và cách B \qty{0.90}{m}. Vật nào có khối lượng lớn hơn, và lớn hơn bao nhiêu lần?
5. Thước mét đồng chất \qty{0.10}{kg} có vật \qty{0.20}{kg} gắn ở đầu \qty{1.00}{m}. Tìm khối tâm, đo từ đầu kia của thước.
:::
