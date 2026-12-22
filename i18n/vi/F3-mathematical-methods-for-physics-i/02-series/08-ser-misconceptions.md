---
title: Các quan niệm sai
source: content/F3-mathematical-methods-for-physics-i/02-series/08-ser-misconceptions.md
source_hash: "5b7faff0"
translator: agent
reviewed_by: ""
---

Sáu quan niệm sai sau đây về đạo hàm và chuỗi rất hay gặp, kể cả ở những sinh viên đã biết khai triển một hàm. Mỗi quan niệm đi kèm bằng chứng cho thấy nó sai.

::: misconception mis:ser-more-terms (Thêm số hạng luôn làm chuỗi tốt hơn)
Bên trong bán kính hội tụ, cứ thêm số hạng thì chuỗi tốt lên, dù có thể chậm. Bên ngoài, chuỗi không hội tụ, và càng thêm số hạng càng tệ. Chuỗi của $\ln(1 + x)$ hội tụ khi $\lvert x \rvert < 1$ (@sec:ser-taylor). Tại $x = 1{,}5$ các số hạng $1{,}5^n/n$ tăng dần, và các tổng riêng dao động ngày càng xa $\ln 2{,}5 = 0{,}916$ (@fig:ser-misc-more-terms). Chuỗi của chu kì con lắc hết hiệu lực tại $180^\circ$, nơi chu kì là vô hạn (@sec:ser-pendulum). Trước khi thêm số hạng, hãy xem tham số nhỏ có nằm trong bán kính hội tụ không, và các số hạng có giảm dần không.
:::

::: figure fig:ser-misc-more-terms {fig=f3-02-misc-more-terms width=0.8}
Các tổng riêng của chuỗi của $\ln(1 + x)$ theo số số hạng từ 1 đến 12. Tại $x = 0{,}5$ (các chấm nối bằng nét liền), chúng ổn định ở $\ln 1{,}5$. Tại $x = 1{,}5$ (các vòng tròn rỗng, nét đứt), chúng dao động rộng hơn sau mỗi bước: 1,5; 0,375; 1,5; 0,234; 1,753, và cứ thế. Giá trị $\ln 2{,}5 = 0{,}916$ là đường màu nhấn.
:::

::: misconception mis:ser-small-angle-ninety (Quy tắc góc nhỏ đúng với mọi góc dưới 90 độ)
Quy tắc $\sin\theta \approx \theta$ có sai số tăng như $\theta^2/6$. Quy tắc đúng đến 1 phần trăm cho tới $14^\circ$, nhưng sai 4,7 phần trăm tại $30^\circ$ (@ex:ser-one-percent). Với chu kì con lắc, giới hạn 1 phần trăm ở gần $23^\circ$. Tại $60^\circ$ chu kì dài hơn $T_0$ 7,3 phần trăm, và tại $90^\circ$ là 18 phần trăm (@sec:ser-pendulum). Không góc nào tự nó là nhỏ: độ chính xác bạn cần quyết định giới hạn.
:::

::: misconception mis:ser-first-order-wrong (Công thức bậc nhất là công thức sai)
Công thức bậc nhất không sai. Nó đúng đến một độ chính xác đã biết, và số hạng tiếp theo cho bạn biết độ chính xác đó. Giá trị $g$ bậc nhất ở độ cao của ISS thấp hơn 1,2 phần trăm, và độ lớn của số hạng tiếp theo, $3(h/R)^2 = 1{,}2$ phần trăm, cho biết điều đó trước khi bạn tính giá trị chính xác (@ex:ser-iss-gravity). Với một ô tô, hiệu chỉnh đầu tiên của động năng theo Newton là 7,5 phần $10^{15}$ (@ex:ser-car-energy). Phần lớn công thức vật lí là công thức bậc nhất, và ta tin dùng được vì biết sai số (@sec:ser-error).
:::

::: misconception mis:ser-parameter-units (Tham số nhỏ có thể có đơn vị)
Nói "độ cao nhỏ" thì chưa có nghĩa gì, chừng nào bạn chưa nói nhỏ so với cái gì. Độ cao \qty{400}{km} là 400 000 khi tính bằng mét và 0,4 khi tính bằng megamét, nhưng $h/R = 0{,}063$ với mọi đơn vị (@sec:ser-small-parameter). Tham số nhỏ là tỉ số của hai đại lượng cùng loại, vì chỉ số thuần túy mới so được với 1. Cũng \qty{400}{km} ấy, so với chiều dài con lắc thì lớn, so với bán kính Trái Đất thì nhỏ.
:::

::: misconception mis:ser-isochronous (Chu kì của con lắc không bao giờ phụ thuộc vào biên độ)
Chu kì của một con lắc tăng theo biên độ, như $T_0(1 + \theta_0^2/16 + \dots)$ (@eq:ser-period-series). Khi dao động nhỏ thì phần tăng này cũng nhỏ, 0,19 phần trăm tại $10^\circ$, nên suốt một thời gian dài không ai để ý. Trong @lab:ser-big-swing, chu kì tại $80^\circ$ dài hơn $T_0$ 13,6 phần trăm, và chỉ với điện thoại đã thấy phần tăng ngay từ $10^\circ$. Đồng hồ quả lắc chạy đúng chỉ vì biên độ nhỏ và ổn định (@sec:ser-pendulum).
:::

::: misconception mis:ser-data-derivative (Đạo hàm từ số liệu tốt ngang với số liệu)
Tính đạo hàm từ số liệu là chia hiệu các số đọc cho bước. Sai số đọc nhỏ $\delta$ trở thành sai số $\delta/h$ của hệ số góc, và có thể đến $4\delta/h^2$ ở đạo hàm bậc hai (@sec:ser-rates). Các độ cao đọc chính xác đến \qty{5}{mm} ở 60 khung hình mỗi giây cho tốc độ có độ bất định \qty{0.3}{m/s} nếu dùng các khung hình liền kề (@fig:ser-misc-noise). Đạo hàm kém chính xác hơn số liệu, và bước càng nhỏ thì càng kém. Hãy dùng bước lớn hơn, hoặc khớp một đường cong trơn với nhiều số đọc.
:::

::: figure fig:ser-misc-noise {fig=f3-02-misc-noise width=0.8}
Tốc độ của một điện thoại đang rơi tại $t = \qty{0.45}{s}$ từ một sai phân trung tâm của các độ cao đọc chính xác đến \qty{5}{mm}, theo bước $h$ từ 1/60 s đến 0,2 s. Các chấm: một bộ số đọc mô phỏng. Dải màu xám: sai số do nhiễu $\pm\delta/h$ quanh tốc độ thực \qty{4.41}{m/s} (đường màu nhấn). Nửa bề rộng của dải là \qty{0.3}{m/s} ở bước nhỏ nhất và \qty{0.025}{m/s} ở bước lớn nhất.
:::
