---
title: Bài tập
source: content/S15-energy-momentum-and-rotation/13-fluids-in-motion/exercises.md
source_hash: "00000000"
translator: agent
reviewed_by: ""
---

Hãy cho mỗi đáp số kèm đơn vị, với số chữ số có nghĩa mà dữ liệu cho phép. Lấy $g = \const{g}$, khối lượng riêng của nước ngọt là \qty{1000}{kg/m^3} và áp suất không khí là \qty{101}{kPa}. Coi nước là chất lỏng không bị nén. Bỏ qua ma sát trong chất lưu và lực cản của không khí, trừ khi bài cho chúng.

## Áp suất

::: exercise exr:flu-heel (Gót giày và con voi) {level=1 kind=computation}
Một người \qty{55}{kg} đứng trong giây lát trên gót của một chiếc giày, gót có diện tích \qty{1.5}{cm^2}. Một con voi \qty{5000}{kg} đứng trên bốn chân, mỗi bàn chân có diện tích \qty{0.12}{m^2}. (a) Tìm áp suất dưới gót giày và áp suất dưới bàn chân con voi. (b) So sánh hai áp suất với nhau, và so sánh áp suất thứ hai với áp suất không khí. Cho biết cái nào dễ làm lõm sàn gỗ mềm hơn, và nêu lí do.
:::

::: exercise exr:flu-tower (Tháp nước) {level=2 kind=context}
Mặt nước trong một tháp nước cao hơn \qty{25}{m} so với một vòi nước ở tầng trệt của một ngôi nhà. Vòi thứ hai ở tầng trên, cao hơn \qty{9.0}{m}. Cả hai vòi đều đóng, nên nước trong ống đứng yên. (a) Tìm áp suất tại vòi ở tầng trệt, cả phần vượt quá áp suất không khí lẫn áp suất toàn phần. (b) Tìm hai áp suất đó tại vòi ở tầng trên, và hiệu áp suất giữa hai vòi. (c) Một máy giặt cần áp suất tại vòi vượt quá áp suất không khí ít nhất \qty{150}{kPa}. Tìm xem mặt nước phải cao hơn vòi đó bao nhiêu để cho áp suất này.
:::

## Nổi và cân vật dưới nước

::: exercise exr:flu-iceberg (Tảng băng trôi) {level=2 kind=context}
Nước đá có khối lượng riêng $\rho_\text{ice} = \qty{917}{kg/m^3}$, còn nước biển có khối lượng riêng $\rho_\text{sea} = \qty{1025}{kg/m^3}$ [@urone2022, Section 11.2]. Một tảng băng trôi nổi trên biển, với một phần thể tích nhô lên trên mặt nước, @fig:flu-exr-iceberg. (a) Chứng tỏ rằng phần thể tích nằm dưới mặt nước chiếm tỉ lệ $\rho_\text{ice}/\rho_\text{sea}$ của toàn bộ thể tích, và tìm giá trị của tỉ lệ này. (b) Một tảng băng trôi có thể tích \qty{2.0e4}{m^3}. Tìm khối lượng và trọng lượng của nó, cùng thể tích phần nước đá dưới mặt nước và phần trên mặt nước. (c) Một khối cùng loại nước đá đó nổi trong nước ngọt. Tìm tỉ lệ thể tích nằm dưới mặt nước, và cho biết khối nước đá nổi cao hơn hay thấp hơn so với khi ở biển.
:::

::: figure fig:flu-exr-iceberg {fig=s15-13-exr-iceberg width=0.7}
Một tảng băng trôi trong nước biển, nhìn theo mặt cắt, với khối lượng riêng của nước đá và của nước biển. Hãy nhìn xem bao nhiêu phần của khối nước đá nhô lên trên mặt nước.
:::

::: exercise exr:flu-statue (Bức tượng có bằng vàng không?) {level=2 kind=data}
Một người bán hàng nói rằng một bức tượng nhỏ làm bằng vàng nguyên chất. Bạn kiểm tra nó bằng một lực kế đọc được tới \qty{0.01}{N}. Lực kế chỉ \qty{4.83}{N} trong không khí và \qty{4.58}{N} khi bức tượng treo ngập hoàn toàn trong nước ngọt. (a) Tìm lực đẩy Archimedes tác dụng lên bức tượng, khối lượng riêng và thể tích của bức tượng. (b) Độ giảm số chỉ có thể sai \qty{0.01}{N}. Lấy lực đẩy Archimedes lần lượt bằng \qty{0.26}{N} và \qty{0.24}{N}, rồi tìm khoảng giá trị của khối lượng riêng. (c) Vàng có khối lượng riêng \qty{19320}{kg/m^3}, còn đồng có \qty{8800}{kg/m^3} [@urone2022, Section 11.2]. Tìm số chỉ dưới nước của một bức tượng bằng đồng có cùng trọng lượng. Cho biết các số chỉ có ủng hộ lời người bán không, và ủng hộ tới mức nào.
:::

## Dòng chảy

::: exercise exr:flu-nozzle (Ống tưới có đầu vòi phun) {level=1 kind=computation}
Một ống tưới vườn có đường kính trong \qty{1.6}{cm}, và nước chảy trong ống với tốc độ \qty{1.2}{m/s}. Đầu vòi phun ở cuối ống có miệng rộng \qty{0.50}{cm}. (a) Tìm lưu lượng theo mét khối mỗi giây và theo lít mỗi phút. (b) Tìm tốc độ của nước khi ra khỏi đầu vòi phun. (c) Tìm thời gian để ống tưới làm đầy một bình tưới \qty{8.0}{L}.
:::

::: exercise exr:flu-stream (Dòng nước chảy từ vòi) {level=2 kind=computation}
Một vòi nước cho ra một dòng nước ổn định, rộng \qty{1.2}{cm}, chuyển động với tốc độ \qty{0.40}{m/s}. (a) Tìm lưu lượng theo mét khối mỗi giây và theo lít mỗi phút. (b) Tìm tốc độ của nước và bề rộng của dòng nước ở \qty{5.0}{cm} và ở \qty{20}{cm} dưới vòi. (c) Tìm xem dòng nước thu hẹp bao nhiêu trong \qty{5.0}{cm} rơi đầu tiên và trong \qty{15}{cm} tiếp theo, rồi giải thích sự khác nhau.
:::

## Phương trình Bernoulli

::: exercise exr:flu-artery (Động mạch bị hẹp) {level=2 kind=context}
Máu có khối lượng riêng \qty{1050}{kg/m^3} [@urone2022, Section 11.2]. Máu chảy với tốc độ \qty{0.30}{m/s} trong một động mạch có đường kính trong \qty{4.0}{mm}. Một mảng mỡ làm một đoạn ngắn của động mạch hẹp lại, chỉ còn rộng \qty{2.0}{mm}. Coi động mạch nằm ngang và máu là chất lỏng không có ma sát. (a) Tìm tốc độ của máu ở phần hẹp, và áp suất ở đó thấp hơn bao nhiêu. (b) Máu thật có một chút ma sát, tức độ nhớt. Nêu điều kiện của phương trình Bernoulli mà máu thật vi phạm. Cho biết độ giảm áp suất thật lớn hơn hay nhỏ hơn đáp số câu (a).
:::

::: exercise exr:flu-best-hole (Khoan lỗ ở đâu) {level=3 kind=derivation}
Một bể rộng đặt trên sàn, chứa nước sâu \qty{1.00}{m}, @fig:flu-exr-best-hole. Thành bể có ba lỗ nhỏ, ở độ cao \qty{0.25}{m}, \qty{0.50}{m} và \qty{0.75}{m} so với sàn. Một lỗ ở độ cao $H$ so với sàn thì ở độ sâu $h$ dưới mặt nước. Tia nước của lỗ ra theo phương ngang và chạm sàn ở khoảng cách ngang $R = 2\sqrt{hH}$ tính từ lỗ, như ở @ex:flu-jet. Coi mực nước không đổi trong khi các tia nước chảy. (a) Tìm $R$ cho mỗi lỗ. Kiểm tra $R$ của lỗ giữa bằng tốc độ của tia nước và thời gian rơi. (b) Cho mặt nước ở độ cao $D$ so với sàn, sao cho $h + H = D$. Chứng tỏ rằng $4hH = D^2 - (h - H)^2$. Dùng kết quả này để tìm độ cao của lỗ có tia nước đi xa nhất, và tầm xa của tia nước đó. (c) Chứng tỏ rằng hai lỗ ở độ cao $H$ và $D - H$ cho tia nước đi xa như nhau.
:::

::: figure fig:flu-exr-best-hole {fig=s15-13-exr-best-hole width=0.6}
Một bể rộng đặt trên sàn, chứa nước sâu \qty{1.00}{m}, có ba lỗ nhỏ ở thành bể, vẽ theo tỉ lệ. Hãy nhìn độ sâu của mỗi lỗ dưới mặt nước và độ cao của lỗ so với sàn.
:::

## Bài thực hành

::: exercise exr:flu-lab-ratio (Thêm một lỗ) {level=1 kind=computation}
Trong một chai giống chai ở @sec:flu-bottle-lab, một lỗ nằm \qty{15}{cm} dưới vạch mực nước và \qty{20}{cm} trên khay. (a) Tìm tốc độ của tia nước và thời gian rơi xuống khay. (b) Tìm tầm xa theo lí thuyết, và kiểm tra nó bằng tích của tốc độ và thời gian. (c) Trong ba lần đo, tia nước chạm khay ở cách thành chai \qty{33.0}{cm}, \qty{33.6}{cm} và \qty{33.2}{cm}. Tìm tầm xa trung bình và tỉ số của nó với tầm xa theo lí thuyết.
:::

::: exercise exr:flu-lab-level (Mực nước hạ nhanh thế nào) {level=2 kind=computation}
Một chai rộng \qty{10.0}{cm} có một lỗ tròn rộng \qty{4.0}{mm} ở thành bên, và chai đã mở nắp. Lỗ ở \qty{20}{cm} dưới mực nước và \qty{12}{cm} trên khay. (a) Tìm tốc độ của tia nước và lưu lượng, theo mét khối mỗi giây và theo lít mỗi phút. (b) Tìm tốc độ hạ của mực nước lúc đầu. Với tốc độ đó, tìm thời gian để mực nước hạ \qty{2.0}{cm}. (c) Tìm tầm xa theo lí thuyết lúc đầu và sau khi mực nước hạ \qty{2.0}{cm}. (d) Một học sinh lấy $h$ ở đầu một lần đo nhưng đọc $R$ ở cuối lần đo. Với một tia nước không mất năng lượng, tìm tỉ số của $R$ với $2\sqrt{hH}$ mà học sinh đó nhận được. Cho biết học sinh kết luận sai điều gì.
:::

::: exercise exr:flu-lab-tall (Chai cao hơn) {level=2 kind=data}
Một nhóm thứ hai làm lại bài thực hành ở @sec:flu-bottle-lab với một chai \qty{2}{L} đặt trên một cái hộp cao \qty{8}{cm}. Ba lỗ của chai ở \qty{5}{cm}, \qty{13}{cm} và \qty{21}{cm} trên đáy chai, còn vạch ở \qty{28}{cm}. @tbl:flu-exr-tall cho các tầm xa. Đó là số đọc mô phỏng, do máy tính tạo ra bằng cùng loại mô hình như ở @tbl:flu-lab-readings. (a) Tìm $h$ và $H$ cho mỗi lỗ. (b) Tìm tầm xa theo lí thuyết và tầm xa trung bình cho mỗi lỗ. (c) Tìm tỉ số của hai giá trị đó cho mỗi lỗ. (d) Mỗi số đọc $R$ có thể sai \qty{0.5}{cm}, còn mỗi số đọc $h$ và $H$ có thể sai \qty{0.3}{cm}. Ước lượng sai số của mỗi tỉ số, và nêu điều nhóm có thể khẳng định.

| Lỗ | $R$ trong ba lần đo (cm) |
| --- | --- |
| dưới | 33,6; 33,2; 32,9 |
| giữa | 34,0; 33,8; 34,6 |
| trên | 27,1; 26,8; 27,1 |

: Tầm xa của ba tia nước từ chai cao hơn. Số đọc mô phỏng. {#tbl:flu-exr-tall}
:::

::: exercise exr:flu-lab-tilt (Lỗ khoan nghiêng) {level=3 kind=derivation}
Một lỗ khoan nghiêng cho tia nước ra khỏi lỗ theo một góc nhỏ $\theta$ phía trên phương ngang, với tốc độ $v = \sqrt{2gh}$. Lỗ ở độ cao $H$ trên khay. Lấy $\theta$ theo radian, nhỏ tới mức $\cos\theta \approx 1$ và $\sin\theta \approx \theta$. (a) Chứng tỏ rằng tia nước rơi xuống khay trong thời gian $t \approx t_0 + v\theta/g$, trong đó $t_0 = \sqrt{2H/g}$ là thời gian rơi của tia nước nằm ngang. (b) Chứng tỏ rằng tầm xa là $R \approx 2\sqrt{hH}\,(1 + \theta\sqrt{h/H})$. (c) Lỗ nghiêng chếch lên \qty{2}{°}. Tìm xem khi đó mỗi tia nước ở @sec:flu-bottle-lab dài thêm bao nhiêu phần. Với lỗ dưới, so sánh kết quả với tầm xa chính xác \qty{35.1}{cm}. (d) Cho biết lỗ nào cần khoan cẩn thận nhất.
:::

## Các quan niệm sai

::: exercise exr:flu-mis-hose (Tia nước làm rát tay) {level=2 kind=context}
Tia nước từ đầu vòi phun làm rát tay. Một học sinh kết luận rằng nước trong tia có áp suất cao hơn nước trong ống. Một ống tưới vườn rộng \qty{2.0}{cm} dẫn nước với tốc độ \qty{0.90}{m/s} tới một đầu vòi phun nằm ngang, rộng \qty{0.70}{cm}. (a) Tìm tốc độ của tia nước và lưu lượng theo lít mỗi phút. (b) Tia nước chuyển động ngoài không khí, nên áp suất của nó là \qty{101}{kPa}. Dùng phương trình Bernoulli để tìm áp suất trong ống. (c) Tia nước đập vào bàn tay và dừng lại ở chính giữa vùng nó đập vào. Tìm áp suất ở đó. (d) Cho biết học sinh nghĩ đúng điều gì và sai điều gì.
:::

::: exercise exr:flu-mis-flask (Cái lon và cái bình) {level=2 kind=context}
Một cái lon có thành thẳng chứa nhiều nước hơn một cái bình thu hẹp dần lên phía trên. Một học sinh kết luận rằng cái lon ép lên đáy mạnh hơn. Cả hai có đáy phẳng \qty{0.020}{m^2} và chứa nước sâu \qty{18}{cm}. Lon chứa \qty{3.6}{L}, còn bình chứa \qty{1.8}{L}. (a) Tìm áp suất của nước ở mỗi đáy, phần vượt quá áp suất không khí. (b) Tìm lực của nước lên mỗi đáy và trọng lượng của nước trong mỗi vật chứa. (c) Nước trong bình nhẹ hơn lực lên đáy bình. Giải thích phần lực còn lại đến từ đâu. (d) Ở thành mỗi vật chứa, \qty{18}{cm} dưới mặt nước, có một lỗ nhỏ mở ra. Tìm tốc độ của mỗi tia nước.
:::
