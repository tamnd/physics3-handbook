---
title: Bức xạ phông vi sóng vũ trụ
source: content/Q1-modern-physics/03-heat-radiation/06-bbr-cmb.md
source_hash: "09f27192"
translator: agent
reviewed_by: ""
---

Vật đen tốt nhất từng được đo không nằm trong phòng thí nghiệm. Đó là bầu trời. Mục này kể bức xạ nền đã được tìm ra như thế nào, làm khớp định luật Planck với 43 điểm của FIRAS, và hỏi phép khớp nói gì và không nói gì.

## Một tiếng ồn từ mọi hướng

Năm 1964 và 1965 Arno Penzias và Robert Wilson ở Phòng thí nghiệm Bell đo tiếng ồn vô tuyến của bầu trời ở $\qty{4.08}{GHz}$ bằng một ăng-ten loa được làm cho các đường truyền vệ tinh. Họ loại bỏ mọi nguồn ồn mà họ biết, từ ăng-ten, máy thu và không khí, và còn lại một phần dư $\qty{3.5}{K}$, với độ bất định $\qty{1.0}{K}$. Nó như nhau theo mọi hướng, và nó không thay đổi từ tháng 7 năm 1964 đến tháng 4 năm 1965 [@penzias1965]. Ở Princeton, một nhóm do Robert Dicke dẫn đầu đang làm một máy thu để tìm bức xạ còn lại từ một vũ trụ sơ khai nóng, và họ đưa ra lời giải thích trong một bài báo ở cùng số tạp chí [@dicke1965].

Một điểm không tạo thành một phổ. Một vật đen ở $\qty{2.7}{K}$ có đỉnh gần $\qty{160}{GHz}$ (@ex:bbr-cmb-peaks), nơi không khí hấp thụ và phát xạ mạnh. Trong 25 năm, các phép đo từ mặt đất, từ khí cầu và từ tên lửa cho các điểm ở các tần số khác nhau, với sai số 10 phần trăm và hơn, và một số điểm không khớp với một vật đen.

## FIRAS

Vệ tinh COBE được phóng vào tháng 11 năm 1989. Thiết bị FIRAS (Far Infrared Absolute Spectrophotometer, máy quang phổ kế tuyệt đối hồng ngoại xa) của nó có hai đầu vào: bầu trời, nhìn qua một loa, và một vật đen tham chiếu bên trong có nhiệt độ được đặt gần nhiệt độ của bầu trời. Thiết bị đo hiệu của hai phổ. Để hiệu chuẩn, một vật đen bên ngoài, một hình nón bằng vật liệu hấp thụ có gắn nhiệt kế, có thể được đưa vào loa thay cho bầu trời [@fixsen2002]. Khi hình nón ở nhiệt độ $T$ cho cùng tín hiệu như bầu trời ở mọi tần số, bầu trời là một vật đen ở nhiệt độ $T$. Một hiệu gần không gần như không phụ thuộc vào sự hiệu chuẩn của đầu thu, phần khó của một phép đo tuyệt đối. Phổ của @fig:bbr-opening, từ dữ liệu năm 1989 và 1990, có 43 tần số từ $\qty{68}{GHz}$ đến $\qty{639}{GHz}$ [@fixsen1996]. Bộ dữ liệu `cobe-firas` cho, ở mỗi tần số, phần dư so với một vật đen ở $\qty{2.725}{K}$ và độ bất định của nó; cường độ là độ chói của vật đen đó cộng với phần dư.

## Phép khớp

::: lab lab:bbr-firas-fit (Làm khớp nhiệt độ của bầu trời) {kind=data data=cobe-firas}
*Mục tiêu.* Tìm nhiệt độ $T$ mà tại đó định luật Planck @eq:bbr-planck-nu khớp tốt nhất với 43 điểm của FIRAS, cùng với độ bất định của nó, và kiểm tra xem phép khớp có tốt không.

*Dữ liệu.* Tệp `data/Q1/cobe-firas/extract/firas-monopole.csv` cho, ở mỗi điểm, số sóng, từ đó suy ra $\nu_i$, cường độ $I_i$ và độ bất định chuẩn $\sigma_i$ của nó [@fixsen1996]. Tệp không cho các tương quan, nên bài thực hành này coi 43 độ bất định là độc lập. Một sai số chung cho mọi điểm, như thang của các nhiệt kế, không nằm trong các độ bất định này; phần cuối của mục này bàn về nó.

*Phân tích.*

1. $T$ tốt nhất làm cho tổng
$$
\chi^2(T) = \sum_{i=1}^{43}\left(\frac{I_i - B_\nu(\nu_i, T)}{\sigma_i}\right)^2
$$ {#eq:bbr-chi2}
nhỏ nhất. Mô hình phụ thuộc vào $T$ một cách phi tuyến, nhưng gần giá trị tốt nhất nó gần tuyến tính: $B_\nu(\nu_i, T) \approx B_\nu(\nu_i, T_0) + J_i(T - T_0)$ với $J_i = \partial B_\nu/\partial T$ tại $T_0$.
2. Với $r_i = I_i - B_\nu(\nu_i, T_0)$, giá trị tốt nhất là
$$
T = T_0 + \frac{\sum_i J_ir_i/\sigma_i^2}{\sum_i J_i^2/\sigma_i^2},
$$ {#eq:bbr-fit-t}
và độ bất định chuẩn của nó là $\sigma_T = (\sum_i J_i^2/\sigma_i^2)^{-1/2}$ (math3:P2). Bắt đầu tại $T_0 = \qty{2.725}{K}$ và lặp lại một lần từ giá trị mới.
3. Tính $\chi^2$ tại $T$ tốt nhất và phần dư của mỗi điểm theo đơn vị $\sigma_i$ của nó.

*Kết quả.* Phép khớp cho $T = \qty{2.725015}{K}$ với $\sigma_T = \qty{7.6e-6}{K}$, và $\chi^2 = 45{,}1$ với 42 bậc tự do. Một phép khớp có mô hình và độ bất định đúng có $\chi^2$ gần số bậc tự do, trong khoảng $\sqrt{2 \times 42} = 9{,}2$, và $45{,}1$ nằm hẳn bên trong. 31 trong 43 phần dư nằm trong một độ bất định chuẩn, gần 68 phần trăm mà một phân bố chuẩn cho, @fig:bbr-firas-fit. Tại chính $\qty{2.725}{K}$, $\chi^2 = 49{,}2$, cao hơn cực tiểu $4{,}1$, nên $T$ tốt nhất cao hơn nhiệt độ của tệp 2 độ bất định chuẩn, tức $\qty{15}{\micro K}$.

*Những điểm cần nghi ngờ.* 43 điểm là trung bình trên toàn bầu trời sau khi bức xạ của Ngân Hà được loại bỏ bằng một mô hình, và mô hình có sai số riêng, lớn nhất ở các tần số cao. Điểm cao nhất, tại $\qty{639}{GHz}$, có độ bất định gấp 28 lần độ bất định của các điểm tốt nhất. Độ dịch $\qty{15}{\micro K}$ không đến từ bầu trời. Trong phạm vi làm tròn, các cường độ của tệp là $B_\nu$ tại $\qty{2.725}{K}$ cộng với các phần dư, với $B_\nu$ tính từ các giá trị của $h$ và $k_\mathrm{B}$ năm 1986. Hằng số $c_2 = hc/k_\mathrm{B} = \qty{1.4387687e-2}{m K}$ của chúng nhỏ hơn giá trị $\qty{1.4387769e-2}{m K}$ ngày nay $5{,}7$ phần triệu. Trong định luật Planck nhiệt độ chỉ xuất hiện qua $c_2/T$, vì $h\nu/(k_\mathrm{B}T) = c_2\nu/(cT)$, và thừa số $2h/c^2$ ở phía trước thay đổi ít hơn 1 phần triệu. Vậy với các hằng số ngày nay, cùng các cường độ đó cho một nhiệt độ cao hơn khoảng $5{,}7$ phần triệu, tức là $\qty{15.5}{\micro K}$. Một thay đổi của một hằng số ở chữ số thứ sáu của nó làm kết quả dịch 2 độ bất định chuẩn, và $\chi^2$ không cho thấy điều đó (@exr:bbr-firas-chi2).
:::

::: figure fig:bbr-firas-fit {fig=q1-03-firas-fit width=1 interactive=firas-fit}
Trái: các phần dư của 43 điểm FIRAS so với định luật Planck ở nhiệt độ tốt nhất, mỗi phần dư chia cho độ bất định chuẩn $\sigma$ của nó, theo tần số; dải từ $-1$ đến 1 được tô. Phải: $\chi^2$ theo $T$ gần cực tiểu, một parabol có điểm thấp nhất tại $\qty{2.725015}{K}$. Đường chấm cao hơn cực tiểu 1; nó cắt parabol cách cực tiểu một độ bất định chuẩn ở mỗi phía. Trong bản động, bạn kéo $T$ và theo dõi các phần dư và $\chi^2$.
:::

## Phép khớp đo cái gì

Độ bất định $\qty{7.6}{\micro K}$ không phải là độ bất định của nhiệt độ bầu trời. Các cường độ của tệp gắn với thang của các nhiệt kế của vật hiệu chuẩn, và phép khớp chỉ tìm xem bầu trời cách nhiệt độ của tệp bao xa trên thang đó. Nhiệt độ tuyệt đối phụ thuộc vào sự hiệu chuẩn của các nhiệt kế: Fixsen và Mather cho $\qty{2.725}{K}$ với độ bất định $\qty{1}{mK}$ [@fixsen2002]. Năm 2009 Fixsen kết hợp FIRAS với các phép đo khác và cho $T = \qty{2.72548}{K}$ với độ bất định $\qty{0.57}{mK}$ [@fixsen2009]. Độ bất định thống kê của phép khớp nhỏ hơn con số này 75 lần. Ở đây, như trong phần lớn các phép đo chính xác, sai số hệ thống đặt giới hạn.

Điều mà phép khớp cho thấy, với độ nhạy rất cao, là hình dạng. Một phổ khác định luật Planck bởi một biến dạng nhỏ sẽ lộ ra trong các phần dư. Khi lấy trọng số $1/\sigma_i^2$, căn quân phương của các phần dư vào khoảng 50 phần triệu của giá trị đỉnh, và không thấy biến dạng nào. Năng lượng đưa vào bức xạ sau vài tháng đầu tiên của vũ trụ sẽ làm thay đổi hình dạng. Từ các phần dư, Fixsen và các cộng sự giới hạn năng lượng như vậy ở mức nhỏ hơn khoảng 1 phần 10 000 năng lượng của bức xạ [@fixsen1996].

## Nó nói gì về vũ trụ sơ khai

Bức xạ là một vật đen vì nó đã từng cân bằng với vật chất. Trong vũ trụ sơ khai, hiđrô bị ion hóa, và các electron tự do tán xạ ánh sáng thường xuyên đến mức vật chất và ánh sáng có cùng một nhiệt độ. Khi vũ trụ nguội đến khoảng $\qty{3000}{K}$, khoảng 380 000 năm sau lúc bắt đầu, các electron kết hợp với các proton thành nguyên tử, và từ đó ánh sáng đi tự do. Sự giãn nở của vũ trụ đã kéo dài mỗi bước sóng theo một thừa số khoảng 1100 kể từ lúc đó. Một sự kéo dài mọi bước sóng theo cùng một thừa số $s$ biến một phổ Planck ở $T$ thành một phổ Planck ở $T/s$ (@ex:bbr-redshift-shape), nên phổ vẫn là phổ của một vật đen, nay ở $\qty{2.7}{K}$. Tập A1 bàn về sự giãn nở. Ở đây, hình dạng của phổ là bằng chứng rằng vũ trụ đã từng nóng và ở trạng thái cân bằng.

::: example ex:bbr-redshift-shape (Một vật đen bị kéo dài là một vật đen)
Cho mọi bước sóng của bức xạ có phổ Planck ở nhiệt độ $T$ bị kéo dài theo thừa số $s$, và cho thể tích tăng theo $s^3$, không có photon nào được tạo ra hay mất đi. Chứng tỏ rằng bức xạ có phổ Planck ở $T/s$.

Số photon trong một đơn vị thể tích trên một đơn vị tần số là $g(\nu)/(e^{h\nu/(k_\mathrm{B}T)} - 1)$ với $g(\nu) = 8\pi\nu^2/c^3$ (@sec:bbr-integrals). Các photon trong một dải $\mathrm{d}\nu$ tại $\nu$ chuyển sang dải $\mathrm{d}\nu/s$ tại $\nu' = \nu/s$, và số của chúng giữ nguyên trong khi thể tích tăng theo $s^3$. Tại $\nu'$, số photon trong một đơn vị thể tích trên một đơn vị tần số khi đó là $s^{-3} \times s \times g(s\nu')/(e^{hs\nu'/(k_\mathrm{B}T)} - 1) = g(\nu')/(e^{h\nu'/(k_\mathrm{B}T/s)} - 1)$, vì $g(s\nu') = s^2g(\nu')$. Đây là định luật Planck ở $T/s$.
:::

::: check chk:bbr-cmb
1. Vì sao FIRAS so sánh bầu trời với một vật đen trên vệ tinh thay vì chỉ đo bầu trời?
2. Phép khớp cho độ bất định $\qty{7.6}{\micro K}$, nhưng nhiệt độ của bầu trời được biết đến $\qty{0.57}{mK}$. Giải thích sự khác nhau.
3. Vì sao một vật đen bị kéo dài vẫn là một vật đen, trong khi phổ bị kéo dài của một bóng đèn không phải là phổ của một bóng đèn nguội hơn?
:::
