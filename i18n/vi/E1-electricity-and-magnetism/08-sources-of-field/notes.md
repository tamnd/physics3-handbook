---
title: Ghi chú
source: content/E1-electricity-and-magnetism/08-sources-of-field/notes.md
source_hash: "32b2fe85"
translator: agent:e1ch08
reviewed_by: ""
---

## Lịch sử

::: note {for=history}
Oersted công bố khám phá của mình bằng tiếng Latinh ngày 21 tháng 7 năm 1820. Trước cuối năm đó, Biot và Savart đã đo được từ trường $1/r$ của một dây dài [@biot1820], và Ampère đã chỉ ra các lực giữa các dòng điện. Laplace đưa ra định luật cho một phần tử dòng điện mà khi cộng lại cho từ trường đo được. Ampère dành sáu năm tiếp theo cho những thí nghiệm cân bằng tỉ mỉ, trong đó một dây di động đứng yên dưới các lực của nhiều dòng điện, và tổng kết chúng vào năm 1826 [@ampere1826]. Maxwell gọi ông là "Newton của điện học". Định nghĩa ampe bằng lực giữa các dây được chấp nhận năm 1948, và được thay thế năm 2019 bằng định nghĩa qua điện tích nguyên tố [@bipm2019].
:::

## Đi tiếp về đâu

Chương 9 cho thấy một nam châm là một tập hợp các vòng dòng điện nhỏ trong các nguyên tử của nó, mỗi vòng là một lưỡng cực như trong @eq:bsv-dipole, và thêm từ trường của vật chất vào định luật Ampère. Chương 10 làm cho thông lượng của $\mathbf{B}$ qua một vòng dây thay đổi theo thời gian, và thấy rằng nó tạo ra một dòng điện. Chương 11 tính năng lượng tích trữ trong từ trường của một ống dây. Chương 12 thấy rằng định luật Ampère dưới dạng @eq:bsv-curl-b không đúng khi điện tích dồn lại, và thêm số hạng còn thiếu. Với số hạng đó, Chương 13 tìm ra các sóng truyền với tốc độ $1/\sqrt{\mu_0\varepsilon_0}$, tốc độ ánh sáng.

## Lực giữa hai đường tròn

Cân cuộn dây của @sec:bsv-coil-lab cần lực giữa hai đường tròn bán kính $R$ trên một trục, cách nhau một khoảng $d$, mỗi đường tròn mang dòng điện $I$. Định luật Biot-Savart cho lực này dưới dạng đóng với các tích phân elliptic đầy đủ $K$ và $E$ của tham số $m = 4R^2/(4R^2 + d^2)$:
$$ F = \frac{\mu_0 I^2 d \sqrt{m}}{4R}\left[\frac{2 - m}{1 - m}\,E(m) - 2K(m)\right] . $$
Khi $d$ nhỏ so với $R$, lực tiến đến $\mu_0 I^2 R/d$, là lực giữa hai dây thẳng dài $2\pi R$. Khi $d$ lớn, lực tiến đến $3\pi\mu_0 I^2 R^4/(2d^4)$, là lực giữa hai lưỡng cực. Tỉ số của $F$ và $\mu_0 I^2 R/d$ là hệ số $\eta$ của @eq:bsv-lab-balance. Với $R = \qty{4.5}{cm}$, nó bằng 0,999 tại $d = \qty{1}{mm}$, 0,949 tại \qty{10}{mm}, 0,904 tại \qty{15}{mm} và 0,851 tại \qty{20}{mm}. Hai cuộn dây $N$ vòng nằm trong các dải mỏng cho lực lớn gấp $N^2$ lần.

## Từ trường tính bằng tích phân số

Chương trình `sims/E1/biot-savart` cắt mỗi dây thành những đoạn thẳng ngắn và cộng từ trường của các đoạn theo định luật Biot-Savart, tại một điểm bất kì trên trục hoặc ngoài trục. Các giá trị cho vòng dây, ống dây và cặp Helmholtz trong chương này khớp với chương trình. Trên trục của một vòng dây bán kính \qty{10}{cm} mang \qty{1}{A}, tổng cho \qty{6.283}{\mu T} tại tâm và khớp với @eq:bsv-loop-axis đến 1 phần $10^{13}$. Ngoài trục, tổng khớp với dạng đóng theo $K$ và $E$. Một ống dây bán kính \qty{2}{cm}, dài \qty{20}{cm}, có 200 vòng và mang \qty{1}{A} có $\mu_0 n I = \qty{1.257}{mT}$. Tổng cho \qty{1.232}{mT} tại tâm, nhỏ hơn 2 phần trăm, và \qty{0.625}{mT} tại mỗi đầu, gần một nửa của $\mu_0 n I$. Trên trục, từ trường sai khác không quá 1 phần trăm so với giá trị tại tâm trong khoảng \qty{3.8}{cm} về mỗi phía của tâm, trong khi từ tâm đến mỗi đầu là \qty{10}{cm}.

Với một cặp Helmholtz bán kính $R$, độ lớn của từ trường sai khác không quá 1 phần trăm so với $B_0$ đến $0{,}314R$ dọc theo trục, và đến $0{,}378R$ tính từ trục trong mặt phẳng giữa. Chuỗi $1 - \tfrac{144}{125}z^4/R^4$ cho $0{,}305R$ trên trục. Với 0,1 phần trăm, hai khoảng cách này là $0{,}173R$ và $0{,}217R$.

Khoảng cách $d = R$ làm cho từ trường phẳng nhất tại tâm, nhưng không cho vùng dài nhất trong 1 phần trăm. Khi hai cuộn dây xa nhau hơn, từ trường có một chỗ trũng nông tại tâm và một đỉnh thấp ở mỗi bên. Tại $d = 1{,}116R$ các đỉnh cao hơn giá trị tại tâm 1 phần trăm, và từ trường sai khác không quá 1 phần trăm so với $B_0$ đến khoảng $0{,}50R$ trên trục, xa gấp 1,6 lần so với tại $d = R$. Với 0,1 phần trăm, khoảng cách tốt nhất là $d = 1{,}036R$, với khoảng cách $0{,}272R$. Vậy khoảng cách của một cặp cuộn dây phụ thuộc vào dung sai mà thí nghiệm cần.

## Các sách khác

Purcell và Morin [@purcell2013] suy ra từ trường của một dòng điện từ điện trường và thuyết tương đối hẹp trong Chương 5 của họ, rồi trình bày định luật Biot-Savart, định luật Ampère và rôta trong Chương 6, ở mức của tập này. Griffiths [@griffiths2017] trình bày cùng các chủ đề trong Chương 5 của ông, và dùng nhiều giải tích vectơ hơn. Feynman, Leighton và Sands [@feynman1964] trình bày từ trường của các dòng điện trong Chương 13 và 14 của họ, và giải thích tại sao từ trường là một hiệu ứng tương đối tính của điện trường.
