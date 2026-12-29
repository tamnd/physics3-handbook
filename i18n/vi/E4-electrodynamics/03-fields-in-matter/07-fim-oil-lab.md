---
title: "Thực hành: một tụ điện dầu"
source: content/E4-electrodynamics/03-fields-in-matter/07-fim-oil-lab.md
source_hash: "485b2fea"
translator: agent
reviewed_by: ""
---

Phần mở đầu khẳng định rằng dầu ăn giúp một tụ điện giữ được điện tích gấp ba lần. Bài thực hành này đo thừa số đó. Một tụ điện làm bằng giấy nhôm đứng trong một cái hộp, và dầu được đổ vào mỗi lần vài xentimét. Nếu dầu lấp đầy một phần $f$ chiều cao của các bản, thì phần nằm dưới mặt dầu là một tụ điện có dầu và phần phía trên là một tụ điện có không khí, đặt cạnh nhau. Hai điện dung cộng lại, và số đọc của đồng hồ là
$$ C(f) = C_\mathrm{L} + C_\mathrm{a}\left[1 + (\varepsilon_\mathrm{r} - 1)f\right] , $$ {#eq:fim-lab-line}
trong đó $C_\mathrm{a}$ là điện dung của các bản trong không khí và $C_\mathrm{L}$ là điện dung của đồng hồ cùng dây nối của nó. Đồ thị của $C$ theo $f$ là một đường thẳng. Độ dốc của nó chia cho tung độ gốc trừ đi $C_\mathrm{L}$ bằng $\varepsilon_\mathrm{r} - 1$, và diện tích các bản cùng khoảng cách giữa chúng triệt tiêu.

::: lab lab:fim-oil-capacitor (Độ điện thẩm của dầu ăn) {kind=home kit=maker}
*Mục tiêu.* Đo điện dung của ba bản giấy nhôm xen kẽ nhau khi dầu ăn dâng lên giữa chúng, và tìm độ điện thẩm tỉ đối của dầu cùng độ bất định của nó.

*Dụng cụ.* Giấy nhôm nhà bếp và băng dính trong. Hai tấm nhựa cứng hình vuông cạnh khoảng \qty{17}{cm}, chẳng hạn nắp hộp đựng thức ăn, và một tấm thứ ba mỏng, chẳng hạn một bìa đựng tài liệu. Ống hút cocktail loại mảnh, đường kính khoảng \qty{2}{mm}. Một hộp nhựa hẹp cao ít nhất \qty{18}{cm} và dài ít nhất \qty{18}{cm}, hoặc một bình cao có thành phẳng. Khoảng \qty{1.5}{L} dầu ngô hoặc dầu hướng dương, ở nhiệt độ phòng. Một cây thước, một bút dạ, và đồng hồ vạn năng của bộ dụng cụ maker, có thang điện dung đọc tới \qty{1}{pF}, kèm hai dây nối có kẹp cá sấu.

*Các bước.*

1. Ước lượng trước. Hai khe $d = \qty{2}{mm}$ giữa các bản $A = \qty{15}{cm} \times \qty{15}{cm}$ làm việc cạnh nhau, nên $C_\mathrm{a} \approx 2\varepsilon_0A/d = \qty{199}{pF}$. Với dầu có $\varepsilon_\mathrm{r} = 3$, các bản sẽ cho số đọc khoảng gấp ba lần.
2. Làm hai bản ngoài. Dán một hình vuông giấy nhôm cạnh \qty{15.0}{cm} lên một mặt của mỗi tấm nhựa cứng, với một dải giấy nhôm hẹp ở mép trên để kẹp. Làm bản giữa. Bọc giấy nhôm lên cả hai mặt của tấm nhựa mỏng, và gấp giấy nhôm vòng qua các mép của nó để hai mặt chạm nhau, với một dải để kẹp ở mép trên. Vuốt phẳng các nếp nhăn.
3. Cắt ống hút thành các đoạn dài \qty{3}{cm}. Dán bốn đoạn lên giấy nhôm của mỗi bản ngoài, gần các góc. Xếp chồng các bản với bản giữa nằm giữa hai mặt giấy nhôm, các đoạn ống hút giữ các khe. Dán băng dính quanh các cạnh của chồng bản, và nối hai dải kẹp của hai bản ngoài bằng một dải giấy nhôm ngắn. @fig:fim-lab cho thấy chồng bản trong hộp của nó.
4. Dựng chồng bản thẳng đứng trong hộp. Dán cây thước lên mặt ngoài của hộp, với vạch không ngang mép dưới của giấy nhôm. Dùng bút đánh dấu lên hộp các mức $2{,}5$, $5$, $7{,}5$, $10$, $12{,}5$ và \qty{15}{cm}.
5. Kẹp dây nối vào đồng hồ và đặt nó ở thang điện dung thấp nhất. Không dùng nút REL của nó. Với các kẹp để hở và giữ ở đúng chỗ chúng sẽ treo trong lúc đọc, lấy năm số đọc: đó là $C_\mathrm{L}$.
6. Kẹp một dây nối vào dải kẹp của bản giữa và một dây vào hai dải kẹp đã nối của hai bản ngoài. Đọc $C$ khi hộp còn rỗng.
7. Rót dầu từ từ dọc theo một thành hộp cho tới khi nó đạt vạch đầu tiên, đợi một phút để các bọt khí giữa các bản nổi lên, rồi đọc $C$. Lặp lại ở mỗi vạch, cho tới mép trên của giấy nhôm. Giữ dây nối ở cùng một chỗ trong suốt quá trình đo.
8. Vẽ $C$ theo $f = h/\qty{15}{cm}$, khớp một đường thẳng, và tìm $\varepsilon_\mathrm{r}$ từ @eq:fim-lab-line.

::: safety
Dầu đổ ra sàn rất trơn: hãy làm việc trên một cái khay, và lau ngay chỗ dầu đổ bằng giấy, rồi bằng nước xà phòng. Không đun nóng dầu. Đồng hồ chỉ đặt một hiệu điện thế nhỏ lên các bản: không bao giờ nối các bản, hay đồng hồ đang ở thang điện dung, với pin, bộ sạc hay ổ cắm điện. Mép cắt của giấy nhôm có thể cứa đứt tay. Khi làm xong, đổ dầu trở lại chai để xử lí; không đổ dầu xuống bồn rửa.
:::
:::

::: figure fig:fim-lab {fig=e4-03-lab width=1}
(a) Bố trí nhìn từ bên cạnh. Ba bản giấy nhôm hình vuông cạnh \qty{15}{cm}, với các khe \qty{2}{mm} được giữ bằng các đoạn ống hút, đứng trong một hộp hẹp, với dầu ở độ cao $h$. Bản giữa là một cực và hai bản ngoài, đã nối với nhau, là cực kia. Dây nối chạy tới đồng hồ. (b) Các số đọc mô phỏng $C$ theo phần lấp đầy $f$, với các thanh sai số của chúng, và đường bình phương tối thiểu có trọng số, cắt $f = 0$ tại \qty{220.5}{pF} và có độ dốc \qty{405.9}{pF}. Dải màu xám ở dưới cùng là $C_\mathrm{L} = \qty{14.0}{pF}$.
:::

## Phân tích

*Số đọc mô phỏng.* Các số đọc dưới đây là số đọc mô phỏng, không phải số đo. Chúng được tính từ @eq:fim-lab-line với $C_\mathrm{L} = \qty{14}{pF}$, $C_\mathrm{a} = \qty{206}{pF}$ và $\varepsilon_\mathrm{r} = 2{,}96$. Phép mô phỏng thêm một sai số ngẫu nhiên \qty{1}{mm} ở mỗi mức và \qty{1}{pF} ở mỗi số đọc, và làm tròn mỗi số đọc tới \qty{1}{pF}, như đồng hồ làm. Hãy tự làm tụ điện của bạn và dùng số liệu của chính bạn.

Năm số đọc khi các kẹp để hở là 14, 14, 14, 13 và \qty{15}{pF}, nên $C_\mathrm{L} = \qty{14.0(4)}{pF}$.

| $h$ (\unit{cm}) | 0 | 2,5 | 5,0 | 7,5 | 10,0 | 12,5 | 15,0 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| $f$ | 0 | 0,167 | 0,333 | 0,500 | 0,667 | 0,833 | 1,000 |
| $C$ (\unit{pF}) | 220 | 290 | 356 | 423 | 487 | 561 | 627 |

Khi hộp rỗng, $C - C_\mathrm{L} = \qty{206}{pF}$, so với ước lượng \qty{199}{pF}. Phần dư 3,5 % là trường ở mép các bản, phần mà ước lượng bỏ qua.

*Phép khớp.* Mỗi số đọc có một sai số do \qty{1}{pF} của đồng hồ và do \qty{1}{mm} của mức dầu, phần sau cho $\qty{1}{mm}/\qty{150}{mm}$ của độ dốc, khoảng \qty{2.7}{pF}. Gộp lại, chúng cho \qty{2.9}{pF} ở mỗi điểm. Đường bình phương tối thiểu có trọng số [@taylor1997] có
$$ C(0) = \qty{220.5(20)}{pF} , \qquad \text{slope} = \qty{405.9(33)}{pF} , $$
và $\chi^2 = 3{,}2$ với 5 bậc tự do. Độ tản mạn có cỡ đúng như các thanh sai số dự đoán, và đường là thẳng: dầu thêm cùng một điện dung cho mỗi xentimét nó dâng lên, như @eq:fim-lab-line nói.

*Độ điện thẩm.* Từ @eq:fim-lab-line, $\varepsilon_\mathrm{r} - 1$ là độ dốc chia cho $C(0) - C_\mathrm{L} = \qty{206.5}{pF}$:
$$ \varepsilon_\mathrm{r} = 1 + \frac{\qty{405.9}{pF}}{\qty{206.5}{pF}} = 2.97 \pm 0.03 . $$
Sai số đến từ sai số của độ dốc và của tung độ gốc, có tính đến mối liên hệ giữa chúng trong phép khớp, và từ $C_\mathrm{L}$. Diện tích và khe triệt tiêu, và mọi sai số trong thang của đồng hồ cũng vậy, vì mọi số đọc đều ở cùng một thang. Đo bằng cầu đo, dầu ngô có $\varepsilon_\mathrm{r} = 2{,}96$ ở \qty{25}{°C}, gần như không đổi từ \qty{330}{Hz} tới \qty{3}{MHz} [@shah2011]. Kết quả phù hợp trong phạm vi sai số của nó.

*Những gì bị bỏ qua.* Các đoạn ống hút chiếm một phần các khe. Bốn đoạn dài \qty{3}{cm} và rộng \qty{2}{mm} trong mỗi khe che khoảng 1 % diện tích các bản. Nếu coi chúng là nhựa đặc với $\varepsilon_\mathrm{r}$ gần 2,3, chúng sẽ làm $\varepsilon_\mathrm{r}$ đo được giảm khoảng 0,04. Chúng rỗng và chứa đầy dầu, nên ảnh hưởng thực nhỏ hơn. Độ điện thẩm của dầu giảm khoảng 0,003 cho mỗi kelvin nó nóng lên [@shah2011], nên cần ghi lại nhiệt độ của dầu. Các bọt khí bị kẹt giữa các bản tác dụng giống như các đoạn ống hút, và một số đọc trôi dần lên trong một phút sau mỗi lần rót cho thấy chúng đang nổi lên.

Tỉ số của hai số đọc ở hai đầu, sau khi trừ phần của dây nối, cho cùng con số chỉ trong một bước: $(627 - 14{,}0)/(220 - 14{,}0) = 2{,}98$. Phép khớp dùng cả bảy số đọc và cho thấy đường là thẳng. Một tỉ số từ hai số đọc có thể che giấu một bọt khí hay một bản bị xê dịch.

::: check chk:fim-oil-lab
1. Vì sao diện tích các bản không xuất hiện trong kết quả, và vì sao $C_\mathrm{L}$ vẫn quan trọng?
2. Với các số đọc trong bảng, đồng hồ sẽ đọc bao nhiêu khi dầu ở mức \qty{9}{cm}?
3. Một người bạn quên trừ $C_\mathrm{L}$. Giá trị $\varepsilon_\mathrm{r}$ của cô ấy lớn quá hay nhỏ quá, và lệch bao nhiêu?
:::
