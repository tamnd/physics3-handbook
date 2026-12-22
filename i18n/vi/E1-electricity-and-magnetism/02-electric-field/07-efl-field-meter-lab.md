---
title: "Thí nghiệm: máy đo điện trường bằng vỏ lon"
source: content/E1-electricity-and-magnetism/02-electric-field/07-efl-field-meter-lab.md
source_hash: "ed06ae7b"
translator: agent:e1ch02
reviewed_by: ""
---

Định luật Coulomb nói rằng điện trường của một vật nhỏ tích điện giảm theo $1/r^2$. Bạn có thể thấy điều này ở nhà không? Một [vỏ lon nước ngọt]{.idx key="máy đo điện trường, vỏ lon"} rỗng và một dải giấy nhôm làm thành một máy đo cho thấy điện trường của một quả bóng bay đã cọ xát. Bạn đo góc của dải nhôm ở một số khoảng cách và tìm số mũ của $r$. @fig:efl-can-meter cho thấy cách bố trí.

::: figure fig:efl-can-meter {fig=e1-02-can-meter width=1}
Cách bố trí. Một vỏ lon rỗng đứng trên một cốc nhựa úp ngược. Một lá nhôm treo từ đỉnh lon, ở phía xa quả bóng. Quả bóng treo trên một sợi chỉ ở khoảng cách $r$ tính từ trục của lon, với tâm ngang độ cao điểm giữa của lon. Lá nhôm xòe ra một góc $\theta$.
:::

::: lab lab:efl-can-meter (Máy đo điện trường bằng vỏ lon) {kind=home kit=kitchen}
*Dụng cụ.* Một vỏ lon nhôm đựng nước uống, rỗng, sạch và khô; một cốc nhựa; giấy nhôm nhà bếp; băng dính; một quả bóng bay; chỉ; một thước kẻ hoặc thước dây. Bạn cũng cần một thước đo góc bằng giấy (in một cái, hoặc vẽ các vạch cách nhau $5^\circ$ trên một tấm bìa), một điện thoại có máy ảnh và một áo len hoặc tóc khô. Làm vào một ngày khô ráo.

*Các bước.*

1. Úp ngược cốc trên bàn, cách tường và các vật bằng kim loại ít nhất \qty{50}{cm}, và đặt lon đứng trên cốc. Cốc cách điện lon với mặt bàn.
2. Cắt một dải giấy nhôm rộng \qty{1}{cm} và dài \qty{5}{cm}. Dán đầu trên của nó vào thành lon gần đỉnh, để dải nhôm buông xuống áp vào lon. Dán thước đo góc vào lon phía sau dải nhôm, với tâm của thước ở đầu trên của dải.
3. Treo quả bóng trên một sợi chỉ từ một cái giá hoặc một cây que, với tâm ngang độ cao điểm giữa của lon, ở phía đối diện với dải nhôm. Đánh dấu trên bàn các khoảng cách $r = 16, 18, \ldots, \qty{28}{cm}$ tính từ trục của lon.
4. Chạm tay vào lon để làm mất hết điện tích trên nó. Cọ xát khắp quả bóng bằng len, và treo nó ở vạch xa nhất.
5. Đợi đến khi lá nhôm đứng yên. Chụp ảnh lá nhôm và thước đo góc từ bên cạnh, và đọc góc $\theta$ của lá nhôm so với phương thẳng đứng.
6. Lần lượt chuyển quả bóng đến từng vạch gần hơn, và lặp lại bước 5. Sau đó quay lại các vạch xa, để xem quả bóng có mất điện tích không. Nếu quả bóng chạm vào lon, chạm tay vào lon, cọ xát lại quả bóng và làm lại từ đầu.

::: safety
Bóng bay và các mảnh của nó có thể làm trẻ nhỏ bị nghẹt thở: để chúng xa trẻ nhỏ và nhặt hết các mảnh của quả bóng bị nổ. Một số người bị dị ứng với cao su latex; dùng bóng bằng vật liệu khác nếu cần. Không cắt lon: mép cắt của lon rất sắc. Chỉ dùng lon rỗng và nguyên vẹn.
:::
:::

## Máy đo hoạt động thế nào

Giả sử quả bóng mang điện âm. Điện trường của nó đẩy các electron tự do của lon sang phía xa, nên phía xa của lon trở nên âm và phía gần trở nên dương. Lá nhôm ở phía xa cũng nhận điện tích âm, và lon đẩy nó ra, như các lá của điện nghiệm ở Chương 1. Điện trường mạnh hơn đẩy nhiều điện tích hơn sang phía xa, và lá nhôm xòe ra nhiều hơn.

Để có một mô hình định lượng, chúng ta cần hai kết quả của các chương sau. Một hình trụ kim loại dài trong điện trường đều vuông góc với trục của nó mang mật độ điện tích $\sigma = 2\varepsilon_0 E$ trên đường thẳng của mặt trụ quay về phía ngược với nguồn của điện trường. Chúng ta dùng kết quả này mà không chứng minh: nó suy ra từ nghiệm của [phương trình Laplace]{.idx} bên ngoài một hình trụ [@griffiths2017]. Một mặt kim loại tích điện chịu một áp suất hướng ra ngoài $\sigma^2/(2\varepsilon_0)$ (Chương 5). Áp suất này tác dụng vuông góc với lá nhôm, tính trung bình tại điểm giữa của lá, và trọng lực cũng đặt tại điểm giữa. Lấy mômen lực đối với đầu trên của lá: lực đẩy của điện trường cân bằng với phần $\sin\theta$ của trọng lượng làm lá quay. Với giấy nhôm có khối lượng $\rho_A$ trên mỗi đơn vị diện tích,
$$ \sin\theta = \frac{\sigma^2}{2\varepsilon_0\,\rho_A g} = \frac{2\varepsilon_0 E^2}{\rho_A g} . $$ {#eq:efl-can-meter}
Giấy nhôm nhà bếp dày từ $\qty{10}{µm}$ đến $\qty{25}{µm}$, tùy hãng và loại. Lấy $\qty{16}{µm}$, một giá trị thường gặp của giấy nhôm loại thường. Khi đó $\rho_A = \qty{2700}{kg/m^3} \times \qty{16e-6}{m} = \qty{0.043}{kg/m^2}$ và $\rho_A g = \qty{0.42}{N/m^2}$. Lá nhôm xòe ra $20^\circ$ trong điện trường $\qty{9.0e4}{N/C}$, thấp hơn nhiều so với điện trường đánh thủng của không khí. Để tìm $\rho_A$ của giấy nhôm nhà bạn, cân một tấm $\qty{0.30}{m} \times \qty{1.0}{m}$ bằng cân nhà bếp rồi chia khối lượng cho diện tích. Với độ dày $\qty{16}{µm}$, tấm đó có khối lượng $\qty{13}{g}$.

Mô hình này thô: lon ngắn, quả bóng không nhỏ, và khi lá nhôm đã nâng lên thì nó không còn là một phần của mặt lon. Nhưng chúng ta chỉ dùng nó cho một điều: $\sin\theta$ tỉ lệ với $E^2$. Nếu điện trường giảm theo $E \propto r^n$, thì $\sin\theta \propto r^{2n}$, và đồ thị log-log của $\sin\theta$ theo $r$ là một đường thẳng có hệ số góc $2n$. Định luật Coulomb dự đoán $n = -2$, tức hệ số góc $-4$.

## Phân tích

Nếu bạn đã làm thí nghiệm, hãy dùng số đo của chính bạn. Các số đo trong bảng là mô phỏng: chúng tôi tạo ra chúng từ @eq:efl-can-meter cho một quả bóng có điện tích $\qty{0.40}{µC}$, thêm sai số đọc đến $1{,}5^\circ$, và làm tròn đến độ.

| $r$ (cm) | 16 | 18 | 20 | 22 | 24 | 26 | 28 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| $\theta$ | $57^\circ$ | $30^\circ$ | $20^\circ$ | $12^\circ$ | $10^\circ$ | $6^\circ$ | $6^\circ$ |
| $\sin\theta$ | 0,839 | 0,500 | 0,342 | 0,208 | 0,174 | 0,105 | 0,105 |

Đặt $x = \log_{10} r$ và $y = \log_{10}\sin\theta$, và khớp một đường thẳng bằng [phương pháp bình phương tối thiểu]{.idx} (math3:P2, Chương 10). Với các số đo này, hệ số góc là $-3{,}89 \pm 0{,}22$, nên
$$ n = \frac{-3.89 \pm 0.22}{2} = -1.95 \pm 0.11 . $$
Kết quả này phù hợp với $n = -2$ trong phạm vi một [sai số chuẩn]{.idx} (@fig:efl-can-loglog).

::: figure fig:efl-can-loglog {fig=e1-02-can-loglog width=0.8}
Các số đo mô phỏng của máy đo bằng vỏ lon, $\sin\theta$ theo $r$ trên trục log-log, với các thanh sai số cho sai số đọc $2^\circ$. Đường bình phương tối thiểu có hệ số góc $-3{,}9$, nên điện trường giảm theo $r^{-1{,}95}$.
:::

Các thanh sai số không như nhau. Sai số đọc $2^\circ$ bằng 2 % của $\sin\theta$ tại $57^\circ$, nhưng bằng 33 % tại $6^\circ$. Vì vậy các điểm xa cho bạn ít thông tin. Phép khớp gán cho mỗi điểm trọng số $1/(\delta y)^2$, với $\delta y$ là thanh sai số của điểm đó, dựa vào các điểm gần (math3:P2, Chương 10). Nó cho hệ số góc $-4{,}09 \pm 0{,}23$, và cùng một kết luận. Để đo tốt hơn, hãy dùng một lá nhẹ hơn, chẳng hạn một dải lá kim loại mỏng bán ở các cửa hàng đồ thủ công, để các điểm xa cho góc lớn hơn.

::: check chk:efl-can-meter
1. Với các số đo của bảng, quả bóng có điện tích gấp đôi. Bạn dự đoán góc bao nhiêu tại \qty{24}{cm}?
2. Bạn dự đoán hệ số góc nào của đồ thị log-log nếu điện trường giảm theo $1/r$, như gần một đường thẳng dài tích điện?
3. Tại sao phép phân tích dùng $\sin\theta$ chứ không dùng $\theta$?
:::
