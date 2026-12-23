---
title: "Thực hành: lực căng và cao độ"
source: content/B1-physics-of-everyday-things/09-music/06-mus-string-lab.md
source_hash: "4643738a"
translator: agent
reviewed_by: ""
---

Một dây guitar dự phòng, một tấm ván và một xô nước có thể kiểm tra định luật của dây đàn ngay tại nhà. Cái xô treo ở đầu dây, nên trọng lượng của nó quyết định lực căng, và một cái cân nhà bếp hay cân hành lí cho biết trọng lượng đó. Một ứng dụng điện thoại đọc cao độ. Thêm nước từng lít một, và cao độ leo lên theo căn bậc hai của trọng lượng, như @eq:mus-fundamental nói. Từ độ leo đó, bạn có thể tìm mật độ khối lượng dài của dây, và so nó với độ rộng in trên bao dây.

::: lab lab:mus-tension-pitch (Lực căng và cao độ) {kind=home kit=phone}
*Mục tiêu.* Đo cao độ của một dây thép ở năm lực căng. Khớp tần số theo căn bậc hai của lực căng bằng một đường thẳng qua gốc, và tìm mật độ khối lượng dài $\mu$ từ hệ số góc của nó. So nó với $\mu$ tính từ độ rộng của sợi dây.

*Dụng cụ.* Một dây guitar bằng thép trơn, dây G của một bộ dây nhẹ, bán với cỡ 0,017 inch, tức $\qty{0.432}{mm}$. Một tấm ván dài khoảng $\qty{80}{cm}$, hai con vít và hai cây bút chì cứng. Một cái xô có quai, một cái ca $\qty{1}{L}$ và nước. Một cái cân hành lí, hoặc một cái cân nhà bếp cân được tới $\qty{6}{kg}$. Một thước dây, hai cái kẹp, kính bảo hộ và chiếc điện thoại có ứng dụng miễn phí phyphox.

::: safety
Đeo kính bảo hộ, và giữ mặt bạn ra khỏi đường thẳng của dây. Một dây bị đứt có thể quất ngược lại. Thêm nước từng lít một và không bao giờ treo lên dây quá $\qty{6}{kg}$, thấp hơn lực kéo của một dây trên cây guitar. Giữ chân bạn ra khỏi chỗ dưới cái xô. Làm việc ở một cái bàn tránh xa bếp, và lau nước đổ ngay lập tức.
:::

@fig:mus-lab-setup cho thấy cách bố trí.

::: figure fig:mus-lab-setup {fig=b1-09-lab-setup width=1}
Một tấm ván kẹp vào một cái bàn, nhìn từ bên cạnh. Một dây guitar chạy từ một con vít ở đầu xa, qua hai cây bút chì cách nhau $\qty{600}{mm}$. Sau đó nó đi qua một con vít thứ hai ở mép bàn, xuống một xô nước. Phần dây giữa hai cây bút chì dao động. Chiếc điện thoại nằm trên tấm ván gần dây. Hình vẽ đúng tỉ lệ, trừ độ rộng của dây.
:::

*Cách làm.*

1. Kẹp tấm ván vào bàn sao cho đầu của nó nằm ở mép bàn. Bắt một con vít gần đầu xa và một con gần mép, mỗi con nhô khỏi mặt gỗ khoảng $\qty{1}{cm}$.
2. Móc đầu có hạt của dây vào con vít ở xa. Dẫn dây qua con vít thứ hai và buộc cái xô vào đầu kia.
3. Luồn hai cây bút chì xuống dưới dây, cách nhau $L = \qty{600}{mm}$. Đo $L$ giữa đỉnh của hai cây bút chì.
4. Nhấc cái xô lên cân, đổ vào $\qty{1}{L}$ nước, và đọc khối lượng $m$ của xô và nước cùng nhau. Để nó treo, và gõ nhẹ tấm ván để dây nằm yên trên con vít.
5. Mở công cụ Audio Autocorrelation của phyphox, công cụ cho thấy tần số của một nốt. Gảy nhẹ dây ở giữa, lệch sang bên khoảng $\qty{1}{mm}$, và đọc tần số sau đó nửa giây. Lặp lại ba lần và lấy trung bình.
6. Thêm một lít nước và lặp lại bước 4 và 5, tới năm lít.

*Phân tích.* Lực căng là trọng lượng của cái xô, $F_\mathrm{T} = mg$. Theo @eq:mus-fundamental, cao độ là $f_1 = \sqrt{F_\mathrm{T}}/(2L\sqrt{\mu})$. Vậy $f_1$ theo $\sqrt{F_\mathrm{T}}$ là một đường thẳng qua gốc với hệ số góc $s = 1/(2L\sqrt{\mu})$, và
$$ \mu = \frac{1}{4L^2 s^2} . $$
Với sợi dây trần, $\mu = \rho\pi d^2/4$ với $\rho = \qty{7850}{kg/m^3}$ cho thép, như trong @sec:mus-strings. Một sợi dây $\qty{0.4318}{mm}$ có $\mu = \qty{1.150}{g/m}$.

*Bản ghi mẫu.* Các số đọc dưới đây là mô phỏng, không phải đo được. Chúng lấy một sợi dây đúng $\qty{0.4318}{mm}$ và $L = \qty{600}{mm}$, với một cái xô rỗng $\qty{0.40}{kg}$. Mỗi cao độ được cộng thêm một sai số ngẫu nhiên khoảng $\qty{0.6}{Hz}$, rồi làm tròn tới $\qty{0.1}{Hz}$. Cột mô hình dùng @eq:mus-fundamental với $\mu = \qty{1.150}{g/m}$.

| Nước (L) | $m$ (kg) | $F_\mathrm{T}$ (N) | $\sqrt{F_\mathrm{T}}$ ($\mathrm{N^{1/2}}$) | $f_1$, mô phỏng (Hz) | Mô hình (Hz) |
| --- | --- | --- | --- | --- | --- |
| 1 | 1,42 | 13,93 | 3,732 | 91,2 | 91,7 |
| 2 | 2,40 | 23,54 | 4,852 | 119,4 | 119,3 |
| 3 | 3,41 | 33,45 | 5,784 | 142,9 | 142,2 |
| 4 | 4,43 | 43,46 | 6,592 | 162,9 | 162,0 |
| 5 | 5,40 | 52,97 | 7,278 | 179,6 | 178,9 |

Đường thẳng tốt nhất qua gốc có hệ số góc $s = \qty{24.66(4)}{Hz/N^{1/2}}$. Các điểm phân tán quanh nó tới $\qty{0.8}{Hz}$, gần với sai số đã thêm vào, và không cho thấy xu hướng nào. Vậy
$$ \mu = \frac{1}{4 \times (\qty{0.600}{m})^2 \times (\qty{24.66}{Hz/N^{1/2}})^2} = \qty{1.142e-3}{kg/m} , $$
tức $\qty{1.142(4)}{g/m}$, với độ bất định lấy từ phép khớp. Độ rộng của sợi dây cho $\qty{1.150}{g/m}$, nhiều hơn 0,7 phần trăm. @fig:mus-lab-fit cho thấy các số đọc và đường thẳng. Trong bản động, các thanh trượt đặt lực căng, chiều dài và $\mu$ của một dây, và cao độ cùng tên của nốt đi theo.

::: figure fig:mus-lab-fit {fig=b1-09-lab-fit width=0.85 interactive=mus-tension}
Cao độ của một dây thép dài $\qty{600}{mm}$ theo căn bậc hai của lực căng của nó. Các chấm là năm số đọc mô phỏng, với một tới năm lít nước trong xô. Đường thẳng là đường tốt nhất qua gốc, với hệ số góc $\qty{24.66}{Hz/N^{1/2}}$. Các số đọc là mô phỏng, không phải đo được.
:::

*Mô hình và giới hạn.* Các số đọc mô phỏng không thể kiểm tra định luật, vì chúng được tạo ra từ nó. Chúng cho thấy phương pháp tìm được $\mu$ tới khoảng 0,3 phần trăm từ các cao độ đọc tới khoảng $\qty{0.6}{Hz}$. Một dây thật thêm các sai số của riêng nó. Dây cọ vào con vít ở chỗ nó gập xuống cái xô. Vì vậy lực căng ở phần dao động có thể khác $mg$ một chút; gõ nhẹ tấm ván giúp nó nằm yên. Các cây bút chì tròn làm $L$ bất định khoảng $\qty{1}{mm}$, điều này làm $\mu$ dời 0,3 phần trăm. Độ cứng của sợi dây mảnh này nâng tần số cơ bản của nó lên chưa tới 0,1 phần trăm (@eq:mus-stiff).

*Câu hỏi.* Cái xô phải nặng bao nhiêu để dây kêu nốt A2, ở $\qty{110}{Hz}$? Một cú gảy mạnh có cho cùng cao độ với một cú gảy nhẹ không?
:::

Các câu trả lời đến từ định luật và các giới hạn của nó. Một cao độ $\qty{110}{Hz}$ cần $F_\mathrm{T} = \mu(2Lf_1)^2 = \qty{1.142e-3}{kg/m} \times (2 \times \qty{0.600}{m} \times \qty{110}{Hz})^2 = \qty{19.9}{N}$, nên cái xô và nước của nó phải có khối lượng $\qty{2.03}{kg}$. Một cú gảy mạnh lúc đầu cho cao độ hơi cao hơn. @eq:mus-fundamental dành cho một dao động nhỏ. Một dao động rộng kéo giãn dây, nên lực căng và cao độ của nó bắt đầu hơi cao rồi lùi về khi dao động tắt dần. Hiệu ứng lớn nhất ở tải nhỏ nhất, và vì thế bước 5 yêu cầu một cú gảy nhẹ và một lần đọc sau đó nửa giây.

Phép khớp và độ rộng khác nhau 0,7 phần trăm. Bao dây ghi độ rộng là 0,017 inch, với hai chữ số. Mọi sợi dây từ 0,0165 tới 0,0175 inch đều mang nhãn đó, nên $\mu$ của nó có thể khác $\qty{1.150}{g/m}$ tới 6 phần trăm. Cao độ đo $\mu$ tốt hơn bao dây nhiều.
