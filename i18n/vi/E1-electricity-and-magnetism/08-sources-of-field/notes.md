---
title: Ghi chú
source: content/E1-electricity-and-magnetism/08-sources-of-field/notes.md
source_hash: "2d16189a"
translator: agent:e1ch08
reviewed_by: ""
---

## Lịch sử

::: note {for=history}
Oersted công bố khám phá của mình bằng tiếng Latin ngày 21 tháng 7 năm 1820. Trước cuối năm đó, Biot và Savart đã đo được từ trường $1/r$ của một dây dài [@biot1820], và Ampère đã chỉ ra các lực giữa các dòng điện. Laplace đưa ra định luật cho một phần tử dòng điện mà khi cộng lại cho từ trường đo được. Ampère dành sáu năm tiếp theo cho những thí nghiệm cân bằng tỉ mỉ, trong đó một dây di động đứng yên dưới các lực của nhiều dòng điện, và tổng kết chúng vào năm 1826 [@ampere1826]. Maxwell gọi ông là "Newton của điện học". Định nghĩa ampe bằng lực giữa các dây được chấp nhận năm 1948, và được thay thế năm 2019 bằng định nghĩa qua điện tích nguyên tố [@bipm2019].
:::

## Đi tiếp về đâu

Chương 9 cho thấy một nam châm là một tập hợp các vòng dòng điện nhỏ trong các nguyên tử của nó, mỗi vòng là một lưỡng cực như trong @eq:bsv-dipole, và thêm từ trường của vật chất vào định luật Ampère. Chương 10 làm cho thông lượng của $\mathbf{B}$ qua một vòng dây thay đổi theo thời gian, và thấy rằng nó tạo ra một dòng điện. Chương 11 tính năng lượng tích trữ trong từ trường của một ống dây. Chương 12 thấy rằng định luật Ampère dưới dạng @eq:bsv-curl-b không đúng khi điện tích dồn lại, và thêm số hạng còn thiếu. Với số hạng đó, Chương 13 tìm thấy các sóng truyền với tốc độ $1/\sqrt{\mu_0\varepsilon_0}$, tốc độ ánh sáng.

## Lực giữa hai đường tròn

Cân cuộn dây của @sec:bsv-coil-lab cần lực giữa hai đường tròn bán kính $R$ trên một trục, cách nhau một khoảng $d$, mỗi đường tròn mang dòng điện $I$. Định luật Biot-Savart cho lực này dưới dạng đóng với các tích phân elliptic đầy đủ $K$ và $E$ của tham số $m = 4R^2/(4R^2 + d^2)$:
$$ F = \frac{\mu_0 I^2 d \sqrt{m}}{4R}\left[\frac{2 - m}{1 - m}\,E(m) - 2K(m)\right] . $$
Khi $d$ nhỏ so với $R$, lực tiến đến $\mu_0 I^2 R/d$, là lực giữa hai dây thẳng dài $2\pi R$. Khi $d$ lớn, lực tiến đến $3\pi\mu_0 I^2 R^4/(2d^4)$, là lực giữa hai lưỡng cực. Tỉ số của $F$ và $\mu_0 I^2 R/d$ là hệ số $\eta$ của @eq:bsv-lab-balance. Với $R = \qty{4.5}{cm}$, nó bằng 0,999 tại $d = \qty{1}{mm}$, 0,949 tại \qty{10}{mm}, 0,904 tại \qty{15}{mm} và 0,851 tại \qty{20}{mm}. Hai cuộn dây $N$ vòng nằm trong các dải mỏng cho lực lớn gấp $N^2$ lần.

## Các sách khác

Purcell và Morin [@purcell2013] suy ra từ trường của một dòng điện từ điện trường và thuyết tương đối hẹp trong Chương 5 của họ, rồi trình bày định luật Biot-Savart, định luật Ampère và rôta trong Chương 6, ở mức của tập này. Griffiths [@griffiths2017] trình bày cùng các chủ đề trong Chương 5 của ông, với nhiều giải tích vectơ hơn. Feynman, Leighton và Sands [@feynman1964] trình bày từ trường của các dòng điện trong Chương 13 và 14 của họ, và giải thích tại sao từ trường là một hiệu ứng tương đối tính của điện trường.
