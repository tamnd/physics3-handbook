---
title: "Thí nghiệm: nước leo lên một tờ giấy ăn"
source: content/F1-estimation-scaling-and-dimensional-analysis/10-self-similarity/06-ssm-wicking-lab.md
source_hash: "9f38628b"
translator: agent:f1
reviewed_by: ""
---

@sec:ssm-rising-liquids đã cho định luật $h \propto \sqrt{t}$ với nước trong các khe của giấy, và @sec:ssm-limits đã cho nơi nó kết thúc. Bạn có thể kiểm tra cả hai với một tờ giấy ăn, một cốc nước màu và camera của một điện thoại. Thí nghiệm cũng kiểm tra cửa sổ của @eq:ssm-window: số mũ chỉ đúng với các điểm nằm bên trong nó.

::: lab lab:ssm-wicking (Nước leo lên một tờ giấy ăn) {kind=home kit=kitchen}
*Mục tiêu.* Quay phim mặt ướt khi nó leo lên một dải giấy ăn. Tìm số mũ của sự dâng lên từ một phép khớp trên các trục logarit, so sánh nó với 1/2, và tìm độ cao nơi sự dâng lên dừng lại.

*Dụng cụ.* Một cuộn giấy ăn. Một cái kéo. Một cốc cao hoặc một cái lọ. Nước và vài giọt phẩm màu thực phẩm. Một cây thước 30 cm, băng dính, một cây bút chì và một cái đĩa cũ. Một điện thoại quay được phim.

*Các bước.*

1. Cắt một dải giấy ăn rộng khoảng 2 cm và dài 25 cm. Cắt dọc theo cuộn, để mọi dải của một lần làm lại có cùng hướng của các sợi.
2. Đổ nước màu vào cốc tới cách miệng cốc khoảng 3 cm, và đặt cốc lên đĩa.
3. Dán đầu trên của dải giấy vào bút chì. Dán cây thước thẳng đứng vào cốc, với vạch 0 ở mặt nước, như trong @fig:ssm-lab-setup.
4. Bắt đầu quay phim. Đặt bút chì ngang qua miệng cốc sao cho đầu dưới của dải giấy ngập khoảng 1 cm trong nước, và để yên ở đó. Lúc bắt đầu dâng lên là khung hình mà dải giấy chạm nước.
5. Quay ít nhất 30 phút, với điện thoại được giữ cố định. Về sau, bạn có thể dừng quay và chụp một ảnh sau mỗi vài phút.
6. Từ đoạn phim, đọc độ cao của mặt ướt trên cây thước tại khoảng 12 thời điểm, gần nhau hơn ở lúc đầu. Lấy thời gian từ bộ đếm của đoạn phim. Ở chỗ mặt ướt không đều, hãy dùng điểm giữa của nó.
7. Vẽ $\log_{10} h$ theo $\log_{10} t$. Khớp một đường thẳng bằng bình phương tối thiểu với các điểm thấp hơn một phần ba độ cao cuối cùng, rồi với mọi điểm.
8. Làm lại với hai dải giấy nữa.

::: safety
Phẩm màu thực phẩm làm bẩn quần áo và mặt bàn. Làm việc trên cái đĩa cũ, và lau ngay các giọt rơi.
:::
:::

::: figure fig:ssm-lab-setup {fig=f1-10-lab-setup width=0.8}
Cách bố trí của @lab:ssm-wicking. Một dải giấy ăn treo từ một cây bút chì đặt ngang qua một cốc nước màu, với đầu dưới ngập trong nước. Một cây thước có vạch 0 ở mặt nước đọc độ cao $h$ của mặt ướt. Không theo tỉ lệ.
:::

## Phân tích

*Số đọc mô phỏng.* Các số đọc trong mục này là mô phỏng, không phải đo thật, nên hãy dùng số đọc của chính bạn. Chúng được tính từ @eq:ssm-rise-full với $h_\text{J} = \qty{12}{cm}$ và $\tau_\text{J} = \qty{1150}{s}$, các giá trị của @fig:ssm-wick-stop. Mỗi độ cao có một sai số ngẫu nhiên khoảng 1 mm, và được đọc tới milimét gần nhất.

| $t$ (s) | $h$ (cm) | $t$ (s) | $h$ (cm) |
| --- | --- | --- | --- |
| 2 | 0,6 | 120 | 4,7 |
| 4 | 0,9 | 240 | 6,1 |
| 8 | 1,3 | 480 | 7,8 |
| 15 | 1,8 | 900 | 9,5 |
| 30 | 2,6 | 1800 | 11,0 |
| 60 | 3,3 | 3600 | 12,0 |

@fig:ssm-lab-data vẽ 12 số đọc. Độ cao cuối cùng là 12,0 cm, và một phần ba của nó là 4 cm. Bảy điểm tới 120 s nằm dưới 4,7 cm, gần như trong giới hạn này. Một phép khớp $\log_{10} h = k + n \log_{10} t$ với bảy điểm này cho
$$ n = 0.498 \pm 0.014 , $$
với $10^{k} = 0.45$ khi $h$ tính bằng xentimét và $t$ tính bằng giây. Giá trị 1/2 nằm trong phạm vi một độ bất định. Hằng số cho $h^{2}/t = \qty{0.20}{cm^2/s}$, tức là $\qty{2.0e-5}{m^2/s}$.

::: figure fig:ssm-lab-data {fig=f1-10-lab-data width=0.8}
Độ cao của mặt ướt theo thời gian, trên các trục logarit, từ các số đọc mô phỏng của mục này. Nét liền: phép khớp với bảy điểm đầu, có hệ số góc 0,498. Nét đứt: phép khớp với cả 12 điểm, có hệ số góc 0,41. Nét chấm: độ cao cuối cùng, 12,0 cm.
:::

Cùng phép khớp đó với cả 12 điểm cho $n = 0.41 \pm 0.02$. Kết quả này sai, vì các điểm muộn nằm ngoài cửa sổ của @eq:ssm-window. Trên các trục logarit, chúng cong ra khỏi đường thẳng và kéo hệ số góc của nó xuống. Các phần dư cho thấy điều này dưới dạng một đường cong. Mặt ướt của mô phỏng dừng gần 12 cm, và độ cao nơi các dải giấy của bạn dừng lại cho bạn $h_\text{J}$.

## Các dải giấy của bạn có thể cho gì

Giấy thật có thể cho một số mũ hơi nhỏ hơn 1/2, vì nhiều lí do. Nước bay hơi từ hai mặt của dải giấy, và các khe không như nhau ở mọi độ cao. Lúc bắt đầu cũng quan trọng: nếu bạn đọc sai khung hình đầu tiên một giây, thời gian của các điểm đầu sai một phần lớn. Hãy bỏ các điểm của vài giây đầu nếu chúng cong ra khỏi đường thẳng.

Rồi kiểm tra định luật bằng phép khớp của bạn. Đọc thời gian để mặt ướt tới 1 cm. Theo @eq:ssm-washburn, thời gian để tới 3 cm dài hơn 9 lần. So sánh điều đó với đoạn phim của bạn. Các dải của những loại giấy khác, như giấy lọc hay giấy báo, cho các giá trị $h^{2}/t$ khác, nhưng cùng một số mũ.

::: check chk:ssm-wicking-lab
1. Một phép khớp với các điểm đầu cho $h = 0.5\ \unit{cm} \times (t/\unit{s})^{0.5}$. Khi nào mặt ướt tới 4 cm, nếu dải giấy vẫn ở trong cửa sổ?
2. Vì sao một phép khớp với mọi điểm cho một số mũ nhỏ hơn 1/2?
3. Một dải giấy lọc tới 2 cm sau 25 s. Hãy tìm $h^{2}/t$ của nó theo mét vuông trên giây.
:::
