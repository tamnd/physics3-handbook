---
title: "Thí nghiệm: vĩ độ của bạn từ thiên cực"
source: content/A1-astronomy/01-the-sky-from-your-window/06-sky-pole-lab.md
source_hash: "d94881c0"
translator: agent:m1ch12
reviewed_by: ""
---

Bạn có thể tự kiểm tra kết quả chính của chương này không? @eq:sky-pole-altitude nói rằng độ cao của thiên cực bằng vĩ độ của bạn. Trong thí nghiệm này, bạn kiểm tra điều đó bằng một điện thoại và một ống giấy. Ở bán cầu bắc, bạn đo độ cao của Polaris; ở xa về phía nam, bạn tìm thiên cực từ chòm Nam Thập Tự. Ở Việt Nam, thiên cực ở thấp, từ khoảng $\qty{9}{°}$ ở Cà Mau đến $\qty{23}{°}$ ở Hà Giang. Thiên cực nam nằm dưới đường chân trời ở đó, nên cách tìm thiên cực bằng chòm Nam Thập Tự không dùng được. Vì vậy ở Việt Nam bạn dùng phương án phía bắc, với tầm nhìn thoáng về phía bắc.

## Polaris không nằm đúng ở thiên cực

Năm 2027, Polaris cách thiên cực $p = \qty{0.62}{°}$. Nó đi một vòng quanh thiên cực trong một ngày sao, nên độ cao của nó dao động giữa $\phi - p$ và $\phi + p$. Thay $\delta = \qty{90}{°} - p$ vào @eq:sky-sin-h. Với $p$ nhỏ, $\cos p \approx 1$ và $\sin p \approx p$, nên
$$ \sin h \approx \sin\phi + p\cos\phi\cos H \approx \sin(\phi + p\cos H) . $$
Khi đó độ cao của Polaris là
$$ h_\mathrm{P} = \phi + p\cos H , $$ {#eq:sky-polaris-correction}
với $p$ tính bằng độ và $H = \theta_\mathrm{L} - \alpha_\mathrm{P}$ là góc giờ của Polaris. Năm 2027, xích kinh của Polaris là $\alpha_\mathrm{P} = \qty{47.19}{°}$, tức 3 h 08,8 min. Sai số của @eq:sky-polaris-correction nhỏ hơn $\qty{0.01}{°}$. @fig:sky-polaris-correction cho thấy số hiệu chỉnh $p\cos H$ trong suốt đêm.

::: figure fig:sky-polaris-correction {fig=a1-01-polaris-correction width=0.9}
Số hiệu chỉnh $h_\mathrm{P} - \phi = p\cos H$ cho Polaris, theo giờ sao địa phương, từ @eq:sky-polaris-correction. Nó bằng $+\qty{0.62}{°}$ khi Polaris ở phía trên thiên cực, lúc $\theta_\mathrm{L} = \qty{3.15}{h}$, và bằng $-\qty{0.62}{°}$ mười hai giờ sao sau đó. Nó bằng không lúc $\theta_\mathrm{L} = \qty{21.15}{h}$ và $\qty{9.15}{h}$. Dấu chấm đánh dấu 20:00 ở Hà Nội ngày 1 tháng 1 năm 2027, $\theta_\mathrm{L} = \qty{2.79}{h}$, khi số hiệu chỉnh là $+\qty{0.617}{°}$.
:::

## Thí nghiệm

::: lab lab:sky-pole-latitude (Vĩ độ của bạn từ thiên cực) {kind=home kit=phone}
*Mục tiêu.* Đo độ cao của thiên cực và so sánh nó với vĩ độ của bạn lấy từ bản đồ hoặc từ GPS của điện thoại.

*Dụng cụ.* Một điện thoại có một chương trình miễn phí hiển thị độ nghiêng, chẳng hạn máy đo độ nghiêng của phyphox [@staacks2018]. Một tờ giấy cứng cuộn thành ống dài khoảng $\qty{15}{cm}$ và rộng $\qty{1}{cm}$, hoặc một ống hút. Băng dính. Một đèn pin ánh sáng đỏ, một cuốn sổ và một người thứ hai. Với phương án vệt sao, cần thêm một chân máy và một điện thoại chụp được một loạt ảnh dài.

*Chuẩn bị.* Dán ống dọc theo cạnh dài của điện thoại, @fig:sky-lab-tube. Kiểm tra điện thoại trước khi ra ngoài. Dựng nó trên cạnh dài trên bàn, như khi bạn cầm nó hướng lên bầu trời, và đọc độ nghiêng. Xoay ngược đầu nó trên cùng một chỗ của mặt bàn và đọc độ nghiêng lần nữa. Một nửa tổng của hai số đọc là độ lệch của điện thoại, và một nửa hiệu của chúng là độ dốc của mặt bàn. Độ lệch là phần mà bạn trừ đi khỏi mọi số đọc.

::: figure fig:sky-lab-tube {fig=a1-01-lab-tube width=0.9}
Ống giấy trên điện thoại. (a) Ống được dán dọc theo cạnh dài của điện thoại, để máy đo độ nghiêng đọc góc của ống so với phương ngang. (b) Bạn ngắm Polaris qua ống, với điện thoại dựng nghiêng trên cạnh, và người giúp bạn đọc góc $h$ trên màn hình. (c) Phép kiểm tra trên một mặt bàn phẳng: điện thoại dựng trên cạnh dài, được đọc một lần, xoay ngược đầu rồi đọc lại.
:::

*Phương án phía bắc: Polaris.* Tìm Polaris từ chòm Bắc Đẩu hoặc từ chòm Tiên Hậu, @fig:sky-map-north. Ở Việt Nam, Polaris ở thấp, @fig:sky-low-pole, và bạn cần một tầm nhìn về phía bắc không có cây cối hay nhà cửa cho đến khoảng $\qty{5}{°}$ trên vĩ độ của bạn. Một bãi biển, một cánh đồng hoặc bờ một hồ nước là tốt nhất.

1. Ngắm Polaris qua ống, sao cho ngôi sao nằm ở giữa lỗ. Nếu được, hãy tì điện thoại vào một cái cột hoặc một bức tường để giữ yên.
2. Người giúp bạn đọc góc và ghi lại, kèm theo thời gian. Đừng nhìn vào màn hình giữa các lần đọc.
3. Đọc mười lần trong vòng mười phút.

::: figure fig:sky-low-pole {fig=a1-01-low-pole width=1}
Đường chân trời phía bắc lúc 20:00 ngày 1 tháng 1 năm 2027, nhìn từ Cà Mau ($\qty{9.2}{°}$ B), Thành phố Hồ Chí Minh ($\qty{10.8}{°}$ B), Hà Nội ($\qty{21.0}{°}$ B) và Hà Giang ($\qty{22.8}{°}$ B), tính bằng `skychart`. Polaris ở cao hơn vĩ độ của mỗi nơi khoảng $\qty{0.6}{°}$, tức ở khoảng $\qty{9.8}{°}$, $\qty{11.4}{°}$, $\qty{21.6}{°}$ và $\qty{23.4}{°}$. Chòm Tiên Hậu ở cao về phía bắc tây bắc ở cả bốn nơi. Dubhe và Merak, hai sao chỉ hướng của chòm Bắc Đẩu, ở cao vài độ trên đường chân trời về phía bắc đông bắc ở Hà Nội và Hà Giang, và ở dưới đường chân trời ở những nơi xa hơn về phía nam.
:::

*Phương án phía nam: chòm Nam Thập Tự.* Ở phía nam vĩ độ khoảng $\qty{20}{°}$ N, thiên cực đủ cao để tìm từ chòm Nam Thập Tự, @fig:sky-crux. Không có ngôi sao sáng nào ở thiên cực nam, nên bạn tìm thiên cực như một điểm giữa các ngôi sao.

1. Lấy thanh dài của chữ thập, từ Gacrux ở đầu qua Acrux ở chân. Độ dài của nó là $\qty{6.0}{°}$.
2. Đi tiếp từ Acrux theo cùng đường thẳng đó thêm bốn lần rưỡi độ dài ấy, khoảng $\qty{27}{°}$.
3. Kiểm tra điểm đó bằng hai sao chỉ hướng, $\alpha$ và $\beta$ Centauri. Một đường thẳng vuông góc với khoảng giữa hai sao, đi qua trung điểm của nó, gặp đường thẳng từ chòm Nam Thập Tự ở gần thiên cực.
4. Ngắm điểm đó qua ống và đọc độ cao của nó, mười lần.

::: figure fig:sky-crux {fig=a1-01-crux width=0.9}
Tìm thiên cực nam (dấu chữ thập). Thanh dài của chòm Nam Thập Tự, từ Gacrux qua Acrux, kéo dài thêm bốn lần rưỡi độ dài, đi qua cách thiên cực $\qty{2.7}{°}$. Đường thẳng đi qua trung điểm của hai sao chỉ hướng $\alpha$ và $\beta$ Centauri và vuông góc với đoạn nối chúng gặp đường kia ở cách thiên cực $\qty{2.9}{°}$. Polaris Australis, $\sigma$ Octantis, cấp sao 5,5, cách thiên cực $\qty{1.2}{°}$ và chỉ thấy được trên một bầu trời tối.
:::

*Phương án vệt sao.* Đặt điện thoại trên chân máy, hướng về thiên cực, sao cho cả thiên cực và đường chân trời đều nằm trong khung hình. Chụp một ảnh mỗi 30 s trong một hoặc hai giờ rồi chồng các ảnh lên nhau, hoặc dùng một lần phơi sáng dài. Các ngôi sao vẽ những cung tròn quanh thiên cực, @fig:sky-trails-fit. Đánh dấu ba điểm trên mỗi vệt trong ba vệt sao, và tìm tâm của đường tròn đi qua mỗi bộ ba điểm. Tâm đó chính là thiên cực, nên các vệt sao không cần hiệu chỉnh cho Polaris. Dùng hai ngôi sao có khoảng cách góc đã biết, chẳng hạn Polaris và Kochab (cách nhau $\qty{16.6}{°}$), để đổi pixel sang độ, rồi đo độ cao của tâm so với đường chân trời.

::: figure fig:sky-trails-fit {fig=a1-01-trails-fit width=1}
Vệt sao từ 20:00 đến 22:00 ngày 1 tháng 1 năm 2027, tính bằng `skychart` cho một trường nhìn $\qty{50}{°}$ nhân $\qty{40}{°}$. (a) Phía bắc Hà Nội. Ba điểm trên mỗi vệt trong ba vệt sao (vòng tròn rỗng) cho ba đường tròn. Tâm của chúng rơi vào thiên cực, ở $\qty{21.03}{°}$ trên đường chân trời, thấp hơn Polaris $\qty{0.62}{°}$. (b) Phía nam Sydney, cùng thời điểm đó, tức 00:00 đến 02:00 ngày 2 tháng 1 ở đó, nơi tâm ở $\qty{33.87}{°}$ trên đường chân trời, với chòm Nam Thập Tự và các sao chỉ hướng ở bên trái. Nếu trời nhiều mây, bạn có thể đo các tâm trên hình này theo cùng cách đó.
:::

*Xử lí số liệu.*

1. Trừ độ lệch của điện thoại khỏi mỗi số đọc. Tìm giá trị trung bình $\bar h$ và độ lệch chuẩn $s$ của mười số đọc. Độ bất định của giá trị trung bình là $s/\sqrt{10}$.
2. Trừ khúc xạ. Không khí nâng một ngôi sao ở độ cao $\qty{10}{°}$ lên $\qty{0.09}{°}$ và ở độ cao $\qty{21}{°}$ lên $\qty{0.04}{°}$, nhỏ so với độ phân tán của các số đọc.
3. Với Polaris, tìm giờ sao địa phương của các lần đọc từ @eq:sky-lst, hoặc từ `skychart`, và trừ $p\cos H$ từ @eq:sky-polaris-correction. Kết quả là vĩ độ $\phi$ của bạn.
4. So sánh nó với vĩ độ mà bản đồ hoặc GPS cho.

*Một bản ghi mẫu.* Bảng dưới đây cho mười số đọc mô phỏng ở Hà Nội lúc 20:00 ngày 1 tháng 1 năm 2027. Chúng đến từ một mô hình với độ lệch của điện thoại là $\qty{0.3}{°}$ và một sai số ngẫu nhiên $\qty{0.4}{°}$ ở mỗi lần đọc. Chúng không phải là một phép đo. Hãy tự đọc và dùng số liệu của chính bạn.

| Lần đọc | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $h$ (°) | 22,0 | 22,0 | 21,7 | 21,1 | 22,5 | 21,8 | 21,9 | 21,6 | 21,8 | 21,6 |

Phép kiểm tra trên mặt bàn cho $\qty{0.4}{°}$ và $\qty{0.2}{°}$, nên độ lệch của điện thoại là $\qty{0.3}{°}$ và mặt bàn dốc $\qty{0.1}{°}$. Giá trị trung bình của các số đọc là $\qty{21.80}{°}$, với $s = \qty{0.36}{°}$, nên giá trị trung bình có độ bất định $\qty{0.36}{°}/\sqrt{10} = \qty{0.11}{°}$. Khi đó
$$ \phi = \qty{21.80}{°} - \qty{0.30}{°} - \qty{0.04}{°} - \qty{0.62}{°} = \qty{20.84}{°} \pm \qty{0.11}{°} . $$
Bản đồ cho $\qty{21.03}{°}$ ở trung tâm Hà Nội. Chênh lệch, $\qty{0.19}{°}$, nhỏ hơn hai lần độ bất định, @fig:sky-lab-results. Nếu không hiệu chỉnh cho Polaris, kết quả sẽ là $\qty{21.46}{°}$, và chênh lệch sẽ bằng bốn lần độ bất định.

::: figure fig:sky-lab-results {fig=a1-01-lab-results width=0.9}
Kết quả mô phỏng, không phải phép đo. (a) Mười số đọc của bản ghi mẫu (các chấm), giá trị trung bình cùng độ bất định của nó, và các bước đi từ giá trị trung bình đến vĩ độ: độ lệch của điện thoại, khúc xạ và số hiệu chỉnh cho Polaris. Kết quả, $\qty{20.84(11)}{°}$, nằm trong phạm vi hai lần độ bất định so với vĩ độ của Hà Nội, $\qty{21.03}{°}$ (đường đứt nét). (b) Mười báo cáo mô phỏng của bạn đọc ở mười nơi, từ Cà Mau đến Helsinki và Sydney, mỗi báo cáo cùng độ bất định của nó, theo vĩ độ trên bản đồ. Các báo cáo ở phía nam, dùng chòm Nam Thập Tự, có thanh sai số lớn hơn. Đường thẳng có hệ số góc 1 và đi qua gốc tọa độ.
:::

*Bản ghi của bạn.* Lập cùng một bảng như vậy với các số đọc của chính bạn. Nếu bạn có bạn bè ở các thành phố khác, hãy gộp kết quả của các bạn trên cùng một đồ thị của $\phi$ đo được theo vĩ độ trên bản đồ, như ở @fig:sky-lab-results (b). Các điểm phải nằm trên một đường thẳng có hệ số góc 1 đi qua gốc tọa độ.

*Những điều đáng ngờ.* Một ống cầm tay khó giữ yên trên một ngôi sao, và đó là phần lớn độ phân tán. Điện thoại đọc độ nghiêng của chính vỏ máy, và ống có thể không song song với vỏ máy. Hãy xoay ngược đầu điện thoại trên ống và ngắm lại ngôi sao: nếu hai giá trị trung bình khác nhau, ống không song song, và trung bình của hai giá trị đó triệt tiêu sai số. Phương án chòm Nam Thập Tự chỉ tìm được thiên cực với sai số khoảng $\qty{3}{°}$, nên nó chỉ kiểm tra @eq:sky-pole-altitude một cách thô; các vệt sao làm tốt hơn.

::: safety
Hãy ra ngoài cùng một người khác, đến một nơi trống trải và an toàn như một khoảng sân, một cánh đồng hay một bãi biển mà bạn đã biết rõ vào ban ngày. Không trèo lên mái nhà, tường hay bồn nước để nhìn rõ hơn. Tránh xa đường giao thông và mép nước khi trời tối. Hãy cho ai đó biết bạn ở đâu, và chỉ quan sát trên những khu đất mà bạn được phép vào. Dùng đèn pin ánh sáng đỏ và cẩn thận khi bước đi. Không bao giờ ngắm Mặt Trời qua ống, và không bao giờ hướng camera của điện thoại vào Mặt Trời hay gần nó. Đừng để chân máy ở chỗ người khác có thể vấp phải.
:::
:::

Phép đo của bạn nối tiếp một chuỗi dài các phép đo. Các nhà hàng hải ngày xưa tìm vĩ độ theo cùng cách đó: từ Polaris vào ban đêm, hoặc vào ban ngày từ Mặt Trời lúc giữa trưa bằng @eq:sky-meridian-altitude. Một kính lục phân làm điều đó chính xác đến một phút góc, còn điện thoại của bạn chính xác đến vài phần mười độ.
