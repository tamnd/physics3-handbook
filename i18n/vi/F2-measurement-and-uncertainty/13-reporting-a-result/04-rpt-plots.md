---
title: Đồ thị và thanh sai số
source: content/F2-measurement-and-uncertainty/13-reporting-a-result/04-rpt-plots.md
source_hash: "d0f9b2f2"
translator: agent
reviewed_by: ""
---

Một đồ thị cho thấy một kết quả nhanh hơn một bảng, và nó cũng có thể gây hiểu lầm nhanh hơn. Lỗi thường gặp nhất là một thanh mà không ai giải thích. Đó là độ tản mạn của các số đọc, độ bất định của một giá trị trung bình, hay một khoảng 95 phần trăm? Mỗi lựa chọn cho một bức tranh khác nhau của cùng một bộ dữ liệu.

## Nói rõ các thanh là gì

@fig:rpt-bars vẽ ba giá trị trung bình của các lần rơi của Chương 12 ba lần, với ba loại thanh. Độ lệch chuẩn $s$ của mười lần rơi vào khoảng 2 ms. Độ bất định chuẩn của giá trị trung bình của chúng, $s/\sqrt{10}$, vào khoảng 0,6 ms, dài bằng một phần ba. Độ bất định mở rộng với $t_{95}(9) = 2{,}262$ nằm ở giữa, gần 1,4 ms. Một người đọc nhầm loại này với loại khác sẽ đánh giá sai kết quả tới 3,2 lần. Vậy chú thích, hoặc một bảng chú giải, phải nói các thanh là gì, cùng với hệ số phủ của chúng nếu chúng là thanh mở rộng. Thanh bằng một độ bất định chuẩn là lựa chọn thông dụng trong vật lí, và các đồ thị của cuốn sách này dùng chúng trừ khi chú thích nói khác.

::: figure fig:rpt-bars {fig=f2-13-bars width=1}
Thời gian rơi trung bình mà điện thoại đọc được trong Phần B của @sec:sys-amplitude-lab, từ các số đọc mô phỏng. Các giá trị trung bình là 447,1; 451,2 và 454,3 ms tại các độ cao điện thoại 0; 0,5 và 1 m. Mỗi giá trị trung bình được vẽ ba lần cạnh nhau với một thanh khác nhau. Bên trái là $\pm s$ của mười lần rơi, khoảng 2 ms. Ở giữa là $\pm u$ của giá trị trung bình, $s/\sqrt{10}$, khoảng 0,6 ms. Bên phải là $\pm U$ với $k = t_{95}(9) = 2{,}262$, khoảng 1,4 ms.
:::

## Chồng lên nhau không phải là một phép kiểm định

Người đọc thường đánh giá hai kết quả qua việc các thanh của chúng có chồng lên nhau hay không. Phép kiểm định tính tương thích trong @sec:cmb-two-results dùng $\zeta$ thay vào đó, và hai cách cho kết luận khác nhau. Lấy hai kết quả độc lập có cùng $u$ và một khoảng cách $\Delta$ giữa chúng, nên $\zeta = \Delta/(\sqrt{2}\,u)$. Các thanh $\pm u$ thôi chạm nhau khi $\Delta > 2u$, tức là tại $\zeta = \sqrt{2} = 1{,}41$. Phép kiểm định của @eq:cmb-compatible cho phép $\lvert \zeta \rvert$ tới 2. Vậy các thanh bằng một độ bất định chuẩn có thể tách rời nhau trong khi các kết quả vẫn tương thích. Các thanh $\pm 2u$ chạm nhau cho tới $\Delta = 4u$, tại $\zeta = 2{,}83$. Vậy các thanh 95 phần trăm có thể chồng lên nhau trong khi các kết quả không qua phép kiểm định. @fig:rpt-overlap cho thấy cả hai trường hợp.

::: figure fig:rpt-overlap {fig=f2-13-overlap width=1}
Hai kết quả có cùng độ bất định chuẩn $u$, là các chấm có thanh trên một trục chia theo đơn vị $u$. (a) Hai kết quả cách nhau $2{,}4u$ với các thanh $\pm u$. Các thanh không chạm nhau, thế nhưng $\zeta = 1{,}70$, và các kết quả tương thích. (b) Hai kết quả cách nhau $3{,}4u$ với các thanh $\pm 2u$. Các thanh chồng lên nhau, thế nhưng $\zeta = 2{,}40$, và các kết quả không qua phép kiểm định.
:::

Các thanh cũng không thể hiện được một hiệp phương sai. Hai kết quả có chung một đầu vào có hiệu với độ bất định nhỏ hơn mức các thanh của chúng gợi ý (@eq:cmb-u-difference). Với chúng, sự chồng lên nhau còn nói được ít hơn nữa. Vậy hãy tính $\zeta$, cùng hiệp phương sai khi có, và coi các thanh là một hình ảnh, không phải một phép kiểm định.

## Thanh theo cả hai chiều

Khi đại lượng trên trục ngang cũng có độ bất định, hãy vẽ cả một thanh ngang. Khi đó một phép khớp cần phương sai hiệu dụng của @eq:lsq-effective-variance, vốn chuyển thanh ngang thành một thanh đứng qua hệ số góc. Bỏ các thanh ngang khỏi đồ thị là giấu một đầu vào khỏi người đọc, ngay cả khi phép khớp đã dùng nó.

## Một đường thẳng và dải của nó

Một đường thẳng khớp trong một báo cáo cho thấy bốn thứ: các điểm với thanh của chúng, đường thẳng, dải của nó và các phần dư. Dải $\pm u(y_0)$ từ @eq:lsq-band cho biết chính đường thẳng được biết rõ đến đâu tại mỗi $x_0$. Các phần dư, theo đơn vị $u$ của mỗi điểm, cho thấy ngay đường thẳng có khớp không (@sec:gof-residual-patterns). @fig:rpt-plot làm điều này cho các lần rơi của Chương 12. Dải hẹp nhất tại độ cao điện thoại 0,542 m, với $u = 0{,}365$ ms. Đó là gần độ cao $H/2$ mà tại đó bài thực hành đọc thời gian rơi. Ba phần dư là $-0{,}31$; 0,52 và $-0{,}27$ theo đơn vị $u$, với $\chi^2 = 0{,}44$ cho một bậc tự do.

::: figure fig:rpt-plot {fig=f2-13-plot width=1}
Đường thẳng của Phần B của @sec:sys-amplitude-lab được vẽ như một báo cáo nên vẽ, từ các số đọc mô phỏng. (a) Thời gian rơi trung bình theo độ cao điện thoại: ba chấm với các thanh $\pm u$ và đường thẳng khớp. Một dải tô quanh đường thẳng cho thấy $\pm u$ của đường thẳng và hẹp nhất gần 0,54 m. (b) Các phần dư chuẩn hóa $z_i$, theo đơn vị $u$, ba chấm tại $-0{,}31$; 0,52 và $-0{,}27$, với các đường nét đứt tại $\pm 1$.
:::

Thêm vài quy tắc làm cho một đồ thị trung thực. Ghi trên mỗi trục đại lượng và đơn vị của nó. Nói trong chú thích các số đọc là đo được hay mô phỏng. Đánh dấu các điểm mà phép khớp bỏ ra, và nói vì sao. Khi một trục không bắt đầu từ không, hãy làm cho điều đó hiện rõ qua các con số của nó.

::: check chk:rpt-plots
1. Một đồ thị cho thấy các giá trị trung bình của mười số đọc với các thanh $\pm s$ của các số đọc. Các thanh phải co lại bao nhiêu lần để cho thấy độ bất định chuẩn của mỗi giá trị trung bình?
2. Hai kết quả độc lập, mỗi kết quả có $u = 0{,}3$, cách nhau 0,7, nên các thanh $\pm u$ của chúng tách rời nhau. Tìm $\zeta$. Các kết quả có tương thích không?
3. Hai kết quả độc lập có các thanh $\pm u$ chồng lên nhau có thể không qua phép kiểm định của @eq:cmb-compatible không?
:::
