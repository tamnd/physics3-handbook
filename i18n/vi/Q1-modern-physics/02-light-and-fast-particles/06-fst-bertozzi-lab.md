---
title: "Thí nghiệm dữ liệu: các electron nhanh của Bertozzi"
source: content/Q1-modern-physics/02-light-and-fast-particles/06-fst-bertozzi-lab.md
source_hash: "fedd0c54"
translator: agent
reviewed_by: ""
---

@sec:fst-speed-limit đã đọc năm lần chạy của Bertozzi bằng mắt, và @sec:fst-momentum-energy đã so sánh chúng với các thời gian mà thuyết tương đối tiên đoán. Trong thí nghiệm này, bạn coi cùng năm thời gian đó là một phép đo của một con số, năng lượng nghỉ $m_\mathrm{e}c^2$ của electron. Nếu $K = (\gamma - 1)mc^2$ đúng, động năng tỉ lệ với $\gamma - 1$, và hệ số góc của đường thẳng là $mc^2$. Bạn không cần bộ dụng cụ nào, chỉ cần một bảng tính hoặc một chương trình ngắn.

## Từ một thời gian đến hệ số Lorentz

Mỗi lần chạy cho một động năng $K$, do máy gia tốc đặt, và một thời gian bay $t$ trên quãng đường $L = \qty{8.4}{m}$. Tốc độ theo đơn vị $c$ và hệ số Lorentz suy ra từ thời gian:

$$ \beta = \frac{L}{ct}, \qquad \gamma - 1 = \frac{1}{\sqrt{1 - \beta^2}} - 1 . $$ {#eq:fst-lab-beta}

Một sai số của $t$ trở thành một sai số của $\gamma$. Một thời gian dài hơn cho một $\beta$ nhỏ hơn, với $\mathrm{d}\beta/\mathrm{d}t = -\beta/t$, và $\mathrm{d}\gamma/\mathrm{d}\beta = \gamma^3\beta$. Vậy một độ bất định nhỏ $\sigma_t$ của thời gian cho

$$ \sigma_\gamma = \gamma^3\beta^2\,\frac{\sigma_t}{t} . $$ {#eq:fst-lab-sigma}

@eq:fst-lab-sigma là số hạng đầu của một chuỗi Taylor, và nó chỉ đúng khi $\sigma_\gamma$ nhỏ so với $\gamma - 1$. Thừa số $\gamma^3$ làm sai số tăng nhanh khi $\beta$ tiến gần 1. Ở $\gamma = 2$, một sai số 1 phần trăm của $t$ là một sai số 6 phần trăm của $\gamma - 1$; ở $\gamma = 6$ nó là một sai số 2,1 của $\gamma$, hai phần năm của $\gamma - 1$. Ở $\beta \geq 1$, @eq:fst-lab-beta không cho $\gamma$ nào cả. Thời gian bay là một cách tốt để đo tốc độ của một electron chậm và là một cách kém để đo năng lượng của một electron nhanh.

::: example ex:fst-lab-first-run (Lần chạy đầu)
Lần chạy $\qty{0.5}{MeV}$ mất $t = \qty{3.23e-8}{s}$. Tìm $\beta$, $\gamma - 1$ và $\sigma_\gamma$ với một độ bất định thời gian $\sigma_t = \qty{0.05e-8}{s}$.

*Lời giải.* @eq:fst-lab-beta cho $ct = \qty{9.6833}{m}$ và $\beta = \qty{8.4}{m}/\qty{9.6833}{m} = 0{,}86747$. Khi đó $1 - \beta^2 = 0{,}24749$, $\gamma = 2{,}0101$ và $\gamma - 1 = 1{,}0101$. @eq:fst-lab-sigma cho $\sigma_\gamma = 8{,}122 \times 0{,}75251 \times 0{,}05/3{,}23 = 0{,}095$. Tiên đoán cho $K = \qty{0.5}{MeV}$ và $mc^2 = \qty{0.511}{MeV}$ là $\gamma - 1 = 0{,}978$, nên lần chạy nằm trên nó $0{,}032$, một phần ba $\sigma_\gamma$.
:::

## Phép khớp

Mô hình là một đường thẳng qua gốc toạ độ, $\gamma - 1 = sK$, với hệ số góc $s = 1/(mc^2)$. Độ bất định nằm ở $\gamma - 1$, không nằm ở $K$, nên $\gamma - 1$ là đại lượng mà phép khớp phải giải thích. Một phép khớp bình phương tối thiểu với trọng số $1/\sigma_{\gamma,i}^2$ cho lần chạy $i$ cho

$$ s = \frac{\sum_i K_i(\gamma_i - 1)/\sigma_{\gamma,i}^2}{\sum_i K_i^2/\sigma_{\gamma,i}^2}, \qquad \sigma_s = \left(\sum_i \frac{K_i^2}{\sigma_{\gamma,i}^2}\right)^{-1/2} . $$ {#eq:fst-lab-fit}

@eq:fst-lab-fit đúng khi các sai số của các lần chạy độc lập với nhau, các năng lượng $K_i$ là chính xác, và các $\sigma_{\gamma,i}$ là các độ bất định chuẩn thật. Khi đó năng lượng nghỉ là $mc^2 = 1/s$ với độ bất định $\sigma_s/s^2$. Tổng

$$ \chi^2 = \sum_i \frac{\left(\gamma_i - 1 - sK_i\right)^2}{\sigma_{\gamma,i}^2} $$ {#eq:fst-lab-chi2}

kiểm tra cả mô hình lẫn các độ bất định. Với $n$ lần chạy và một hệ số góc, $\chi^2$ gần $n - 1$ khi cả hai đều đúng.

## Thí nghiệm

::: lab lab:fst-bertozzi (Các electron nhanh của Bertozzi) {kind=data data=bertozzi1964}
*Mục tiêu.* Tìm năng lượng nghỉ của electron từ năm thời gian bay của Bertozzi (1964), cùng với độ bất định của nó, và kiểm tra xem $K = (\gamma - 1)mc^2$ có mô tả được các lần chạy hay không.

*Dữ liệu.* Bộ dữ liệu `bertozzi1964` (trong `data/Q1/bertozzi1964/`) chứa năm lần chạy [@bertozzi1964]. Các thời gian là bảng của bài báo như các tài liệu giảng dạy trích dẫn. Bài báo không cho độ bất định của mỗi thời gian. Thí nghiệm này lấy $\sigma_t = \qty{0.05e-8}{s}$ cho mỗi lần chạy, như nhau cho tất cả và độc lập giữa các lần chạy. Giá trị này là một giả thiết của thí nghiệm, không phải một giá trị của bài báo.

| $K$ (MeV) | $t$ ($10^{-8}$ s) | $\beta$ | $\gamma - 1$ | $\sigma_\gamma$ |
| --- | --- | --- | --- | --- |
| 0,5 | 3,23 | 0,8675 | 1,010 | 0,095 |
| 1,0 | 3,08 | 0,9097 | 1,408 | 0,188 |
| 1,5 | 2,92 | 0,9596 | 2,553 | 0,707 |
| 4,5 | 2,84 | 0,9866 | 5,13 | 3,94 |
| 15 | 2,80 | 1,0007 | không có | không có |

*Phân tích.*

1. Với mỗi lần chạy, tính $\beta$ và $\gamma - 1$ bằng @eq:fst-lab-beta và $\sigma_\gamma$ bằng @eq:fst-lab-sigma. Kiểm tra các số của bạn với bảng.
2. Vẽ $K$ theo $\gamma - 1$, với một thanh sai số nằm ngang $\pm\sigma_\gamma$ trên mỗi điểm.
3. Khớp đường thẳng $\gamma - 1 = sK$ với các lần chạy có $\gamma$, bằng @eq:fst-lab-fit. Tìm $mc^2 = 1/s$ và độ bất định của nó.
4. Tính $\chi^2$ bằng @eq:fst-lab-chi2, và phần dư của mỗi lần chạy theo đơn vị $\sigma_\gamma$ của nó.
5. So sánh $mc^2$ của bạn với $\qty{0.511}{MeV}$ [@mohr2025]. Chúng khác nhau bao nhiêu độ bất định chuẩn?
6. Tìm trọng số của mỗi lần chạy, $K_i^2/\sigma_{\gamma,i}^2$, theo phần của tổng. Những lần chạy nào quyết định kết quả?

*Kết quả.* Bốn lần chạy có $\beta < 1$ cho $s = \qty{1.70(13)}{1/MeV}$, nên

$$ m_\mathrm{e}c^2 = \qty{0.589(44)}{MeV} , $$

@fig:fst-lab-fit. Giá trị của CODATA, $\qty{0.511}{MeV}$, nằm dưới nó 1,8 độ bất định chuẩn. Phép khớp có $\chi^2 = 5{,}7$ với 3 bậc tự do; một giá trị lớn như vậy hoặc lớn hơn xuất hiện do ngẫu nhiên trong 13 phần trăm các phép khớp như thế, nên mô hình đạt yêu cầu, nhưng chỉ vừa đủ. Các phần dư là $+1{,}70$, $-1{,}55$, $+0{,}01$ và $-0{,}64$ theo đơn vị $\sigma_\gamma$. Lần chạy $\qty{1.0}{MeV}$ là lần mà @sec:fst-momentum-energy thấy chậm $\qty{0.10e-8}{s}$.

Các trọng số là 45, 46, 7 và 2 phần trăm. Hai lần chạy chậm nhất quyết định kết quả, và lần chạy $\qty{4.5}{MeV}$ gần như không đóng góp gì, vì $\sigma_\gamma$ của nó bằng ba phần tư $\gamma - 1$ của nó. Một phép khớp không có trọng số, $K = a(\gamma - 1)$ bằng bình phương tối thiểu thông thường, cho $a = \qty{0.805}{MeV}$: nó đi theo lần chạy $\qty{4.5}{MeV}$, lần kém chắc chắn nhất trong bốn lần, và nó sai vì lí do đó.

::: figure fig:fst-lab-fit {fig=q1-02-lab-fit width=0.8}
Động năng của bốn lần chạy của Bertozzi theo $\gamma - 1$ suy từ thời gian bay của chúng [@bertozzi1964]. Các thanh sai số đến từ độ bất định thời gian giả định $\sigma_t = \qty{0.05e-8}{s}$ qua @eq:fst-lab-sigma; bài báo không cho độ bất định nào. Đường thẳng có trọng số qua gốc toạ độ (nét liền) có hệ số góc $mc^2 = \qty{0.589(44)}{MeV}$; đường nét đứt có hệ số góc $m_\mathrm{e}c^2 = \qty{0.511}{MeV}$. Lần chạy $\qty{15}{MeV}$ có $\beta > 1$ và không có điểm nào.
:::

*Những điểm cần nghi ngờ.* Độ bất định của kết quả dựa trên $\sigma_t$ giả định. Với $\sigma_t = \qty{0.10e-8}{s}$, phép khớp cho cùng $mc^2$, vì mọi trọng số thay đổi theo cùng một thừa số, nhưng độ bất định tăng gấp đôi thành $\qty{0.088}{MeV}$ và $\chi^2$ giảm xuống 1,4. Giá trị $\chi^2 = 5{,}7$ gợi ý rằng độ tản mát của các lần chạy hơi lớn hơn $\qty{0.05e-8}{s}$.

Năm lần chạy dùng chung độ dài quãng đường và điểm không của đồng hồ, tức độ trễ của các dây cáp giữa hai tín hiệu. Một sai số ở một trong hai đại lượng đó dịch mọi $\beta$ theo cùng một hướng, nên nó không triệt tiêu khi lấy trung bình trên các lần chạy, và @eq:fst-lab-fit, vốn giả thiết các sai số độc lập, không tính đến nó. Với một quãng đường dài hơn 1 phần trăm, $\qty{8.484}{m}$, phép khớp cho $\qty{0.536}{MeV}$; với một quãng đường ngắn hơn 1 phần trăm, nó cho $\qty{0.685}{MeV}$, và lần chạy $\qty{15}{MeV}$ khi đó có $\beta < 1$ và đi vào phép khớp. Một sai số 1 phần trăm của $L$ dịch kết quả nhiều hơn độ bất định đến từ mọi thời gian.

Lần chạy $\qty{15}{MeV}$ có $\beta = 1{,}0007$. Với $\sigma_t = \qty{0.05e-8}{s}$, đây là $\beta = 1{,}001 \pm 0{,}018$, phù hợp với $c$. Thuyết tương đối tiên đoán $t = \qty{2.8035e-8}{s}$, và ánh sáng mất $L/c = \qty{2.8019e-8}{s}$. Hiệu, $\qty{1.5e-11}{s}$, nhỏ hơn $\sigma_t$ khoảng 30 lần, nên lần chạy này không phân biệt được một electron $\qty{15}{MeV}$ với ánh sáng. Nó kiểm tra giới hạn tốc độ, không kiểm tra năng lượng nghỉ.

Các năng lượng $K$ đến từ máy gia tốc. Nhiệt lượng kế ở cuối quãng đường đã kiểm tra chúng (@sec:fst-speed-limit), nên thí nghiệm kiểm tra mối liên hệ giữa năng lượng và tốc độ, không kiểm tra máy gia tốc.

*Bản ghi của bạn.* Làm lại phép khớp với một $\sigma_t$ do bạn chọn, và với một quãng đường $\qty{8.3}{m}$ và $\qty{8.5}{m}$. Sau đó thử Newton: tính $mc^2 = 2K/\beta^2$ cho mỗi lần chạy, như $K = \frac{1}{2}mv^2$ đòi hỏi. Bạn được $\qty{1.33}{MeV}$, $\qty{2.42}{MeV}$, $\qty{3.26}{MeV}$, $\qty{9.25}{MeV}$ và $\qty{29.96}{MeV}$, mỗi lần chạy một giá trị, tăng theo $K$. Không có một khối lượng duy nhất nào khớp với quy tắc của Newton; một năng lượng nghỉ duy nhất, trong phạm vi độ bất định của nó, khớp với mọi lần chạy theo thuyết tương đối.
:::

Năm thời gian bay, đọc trên một máy hiện sóng năm 1964, cho năng lượng nghỉ của electron chính xác đến 7,5 phần trăm, và giá trị này phù hợp với giá trị hiện đại trong phạm vi hai độ bất định chuẩn. Thí nghiệm cũng cho thấy giới hạn của phương pháp: gần $c$ tốc độ thay đổi quá ít, và một thời gian bay gần như không nói gì về năng lượng. Để cân các electron nhanh, các nhà vật lí bẻ cong chúng trong một từ trường, cách này đo trực tiếp động lượng $p = \gamma mv$.
