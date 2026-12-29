---
title: Các quan niệm sai
source: content/E4-electrodynamics/02-multipoles/08-mpl-misconceptions.md
source_hash: "b23f92c2"
translator: agent
reviewed_by: ""
---

Có sáu ý nghĩ sai hay gặp về đa cực. Mỗi ý dưới đây đi kèm bằng chứng cho thấy nó sai.

::: misconception mis:mpl-neutral-no-field (Một vật trung hoà không có trường ở bên ngoài)
Điện tích toàn phần bằng không chỉ loại bỏ số hạng đầu tiên của @eq:mpl-expansion (@sec:mpl-expansion). Phần nào trong các mômen mà các điện tích không triệt tiêu nhau thì vẫn tạo ra trường. Một phân tử nước trung hoà về điện, nhưng mômen lưỡng cực \qty{6.2e-30}{C.m} của nó tạo ra một trường giảm theo $1/r^3$ và góp phần giữ các phân tử nước lỏng lại với nhau (@ex:mpl-water). Phân tử cacbon điôxit còn không có cả mômen lưỡng cực, nhưng mômen tứ cực của nó, \qty{-14.3e-40}{C.m^2}, đã được đo (@ex:mpl-co2). Chỉ một vật có mọi mômen bằng không, như một quả cầu tích điện được bao quanh bởi một vỏ cầu mang điện tích trái dấu, mới không có trường ở bên ngoài, và điều đó đòi hỏi đối xứng chính xác.
:::

::: misconception mis:mpl-origin (Mômen lưỡng cực của mọi vật đều phụ thuộc vào gốc toạ độ)
Dời gốc toạ độ một đoạn $\mathbf{a}$ làm mômen lưỡng cực thay đổi một lượng $-q\mathbf{a}$, với $q$ là điện tích toàn phần (@eq:mpl-shift-p, @sec:mpl-expansion). Với một vật trung hoà, độ thay đổi bằng không, và mômen lưỡng cực thuộc về chính vật, không thuộc về cách chọn gốc toạ độ (@thm:mpl-first-moment). Mômen lưỡng cực của một phân tử nước chỉ có một giá trị, dù lấy điểm nào làm gốc toạ độ. Cái phụ thuộc vào gốc toạ độ là mômen lưỡng cực của một vật mang điện, như một ion. Quy tắc ấy cũng đúng ở bậc tiếp theo: mômen tứ cực phụ thuộc vào gốc toạ độ, trừ khi cả điện tích lẫn mômen lưỡng cực đều bằng không (@eq:mpl-shift-q).
:::

::: misconception mis:mpl-magnet-square (Từ trường của nam châm giảm theo $1/r^2$)
Hình dung nam châm như một cực bắc và một cực nam, mỗi cực có một trường giống trường của điện tích, cho hai trường $1/r^2$ ngược dấu nhau. Ở xa, chúng triệt tiêu nhau và chỉ còn một trường $1/r^3$, trường của lưỡng cực (@eq:mpl-magnetic-field). Người ta chưa bao giờ tìm thấy cực từ tự do, nên nam châm không có số hạng đơn cực, và ở khoảng cách lớn so với kích thước của nó, từ trường giảm theo $1/r^3$. Trong bài thực hành, một đĩa cho độ dốc $-2{,}998(24)$ từ 5 tới \qty{15}{cm} (@lab:mpl-magnet-quadrupole). Đó là lí do lực giữa hai nam châm giảm theo $1/r^4$ (@ex:mpl-snap), và vì sao một nam châm giữ được tờ giấy trên cửa tủ lạnh lại không làm lệch được một cái la bàn ở đầu kia căn phòng.
:::

::: misconception mis:mpl-cancel (Hai lưỡng cực ngược chiều triệt tiêu nhau hoàn toàn)
Hai lưỡng cực bằng nhau hướng ngược chiều nhau không có mômen lưỡng cực tổng, nhưng chúng không nằm ở cùng một chỗ, nên trường của chúng không triệt tiêu nhau. Phần còn lại là một trường tứ cực giảm theo $1/r^4$, nhanh hơn một bậc, với độ lớn do khoảng cách $s$ giữa chúng quyết định. Ở gần cặp lưỡng cực, trường này không hề yếu. Trong bài thực hành, ở \qty{3}{cm} hai đĩa cho số đọc \qty{993}{\micro T}, còn một đĩa đứng riêng cho \qty{923}{\micro T}. Chỉ ở khoảng cách lớn so với $s$ thì cặp đĩa mới yếu đi, còn một phần sáu của một đĩa ở \qty{15}{cm} (@lab:mpl-magnet-quadrupole).
:::

::: misconception mis:mpl-quad-two-dipoles (Tứ cực chỉ là hai lưỡng cực, không hơn)
Hai lưỡng cực ngược chiều là một cách tạo ra tứ cực, nhưng mômen tứ cực là một tenxơ đối xứng không có vết, có năm thành phần độc lập (@eq:mpl-moments, @sec:mpl-quadrupole), và hầu hết các tứ cực không được ghép từ các lưỡng cực. Một hạt nhân dài hơn bề ngang của nó một chút, hay chỗ phình của Trái Đất ở xích đạo, có mômen tứ cực do một phân bố trơn của điện tích hay khối lượng (@eq:mpl-nuclear-q, @eq:mpl-gravity). Ngược lại, hai lưỡng cực thật lại nhiều hơn một tứ cực: cặp đĩa của bài thực hành còn có một số hạng $1/r^6$, làm trường của nó tăng thêm 9,3 % ở \qty{3}{cm} (@eq:mpl-lab-pair). Tứ cực là số hạng bậc hai của một chuỗi, không phải một danh sách linh kiện.
:::

::: misconception mis:mpl-down-to-source (Công thức lưỡng cực đúng tới tận nguồn)
@eq:mpl-dipole-field là số hạng đầu tiên của một chuỗi theo $d/r$, với $d$ là kích thước của nguồn, và nó chỉ đúng khi $r \gg d$. Gần nguồn, các mômen bậc cao cộng thêm vào: ở cách tâm \qty{1.5}{cm}, từ trường của một nam châm đĩa cao hơn từ trường lưỡng cực 11 % (@lab:mpl-magnet-quadrupole). Bên trong nguồn, công thức hoàn toàn sai. Trường trung bình của một vòng dòng điện trên một quả cầu bao quanh nó hướng theo mômen, còn trường trung bình của một cặp điện tích thì hướng ngược mômen. Cả hai đều không có mặt trong trường xa (@eq:mpl-mean-fields). Vạch siêu tinh tế của hydro ở \qty{21}{cm} đến từ phần ấy của trường: một mô hình coi proton là hai cực từ cho độ tách chỉ bằng một nửa, với thứ tự các mức bị đảo ngược (@ex:mpl-hydrogen).
:::
