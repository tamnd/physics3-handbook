---
title: Ghi chú
source: content/F3-mathematical-methods-for-physics-i/08-integral-theorems/notes.md
source_hash: "f53a8472"
translator: agent
reviewed_by: ""
---

## Lịch sử

::: note {for=history}
Lagrange và Gauss đã biến các tích phân thể tích thành các tích phân mặt trong những trường hợp riêng, Gauss vào năm 1813 cho lực hút của một ellipsoid. Mikhail Ostrogradsky chứng minh định lí divergence ở dạng tổng quát vào năm 1826 [@katz1979]. George Green dùng nó trong tiểu luận năm 1828 của ông về điện và từ [@green1828]. William Thomson, sau này là Lord Kelvin, viết định lí mà ta gọi là định lí Stokes trong một lá thư gửi George Gabriel Stokes vào tháng 7 năm 1850. Stokes đặt nó thành một câu hỏi của kì thi Giải thưởng Smith ở Cambridge năm 1854, và tên ông gắn liền với nó từ đó [@katz1979]. Maxwell đã dự kì thi đó. Ông cũng thêm vào định luật Ampère số hạng của điện trường biến thiên mà @exr:ith-capacitor tìm ra, số hạng làm các định luật phù hợp với phương trình liên tục. Bài báo năm 1865 của ông phát biểu các định luật với số hạng đó [@maxwell1865]. Các từ divergence và rôta (curl) đến sau, từ Maxwell và Clifford, và các kí hiệu $\nabla\cdot$ và $\nabla\times$ đến từ Gibbs; bản thân kí hiệu $\nabla$ có từ Hamilton [@crowe1967]. Từ đó đến nay chưa tìm thấy từ tích nào. Một vòng siêu dẫn đã ghi được một sự kiện ứng viên vào năm 1982 [@cabrera1982], và chưa có sự kiện nào sau đó được xác nhận, như E1 nói trong @sec:bsv-differential.
:::

## Đi tiếp về đâu

Chương 9 viết divergence và rôta trong các tọa độ trụ và cầu. Chương đó lấy thông lượng ra khỏi một hộp cong và lưu số quanh một vòng cong, tức là các lập luận của @sec:ith-gauss-theorem và @sec:ith-stokes-theorem trên các hình dạng khác. Chương đó cũng chứng tỏ rằng $\nabla^2(1/r) = 0$ ở xa gốc, là trường $\mathbf{r}/r^3$ của @sec:ith-gauss-theorem ở một dạng khác. Ngoài tập này, E1 dùng định luật Gauss, định luật Ampère và định luật Faraday ở cả hai dạng. Chương 12 của E1 thêm dòng điện dịch và viết bốn định luật của trường cùng nhau.

## Chứng minh và Lean

Math 3.0 cho chứng minh của các định lí mà chương này trình bày bằng các hộp và các vòng. Định lí Green ở math3:N2, Chương 13, còn định lí Stokes và định lí divergence trong không gian ở math3:N2, Chương 15. Cả hai là các trường hợp của một định lí về các dạng vi phân, $\int_{\partial M} \omega = \int_M \mathrm{d}\omega$, ở math3:N2, Chương 16, và ở math3:G4 trên các đa tạp.

Kế hoạch của tập này nêu ba mục tiêu Lean cho chương. Mục tiêu thứ nhất là định lí divergence trên một hộp, mà Mathlib có dưới tên `integral_divergence_of_hasFDerivWithinAt_off_countable`, với hình lập phương của @sec:ith-gauss-theorem làm phép kiểm tra. Mục tiêu thứ hai là định lí Green trên một hình chữ nhật, trường hợp phẳng của định lí Stokes. Mục tiêu thứ ba là phương trình liên tục suy từ định lí divergence trên các hộp, cho một khối lượng riêng và một dòng trơn. Chưa có nhãn nào của chương này được gắn với một khai báo Lean. Hai định lí trên các mặt cong chưa có trong Mathlib ở phiên bản được ghim. Vì vậy @thm:ith-divergence và @thm:ith-stokes mang `lean="none: ..."` với lí do đó, và chứng minh của chúng được để lại cho math3:N2.

## Một định lí đúng trên một lưới

Lập luận về các hộp nhỏ là chính xác với một tổng trên một lưới. Hãy gán cho mỗi ô thông lượng ra khỏi các mặt của riêng nó. Các mặt bên trong triệt tiêu theo từng cặp, và tổng trên các ô bằng thông lượng ra khỏi các mặt ngoài đến chữ số cuối cùng, như chương trình của @exr:ith-go-cube cho thấy. Chỉ bước đi từ thông lượng của một ô đến divergence nhân với thể tích của ô là một phép gần đúng, với sai số giảm theo bình phương của bước lưới. Các chương trình mô phỏng chất lưu và trường bằng phương pháp thể tích hữu hạn giữ các thông lượng qua các mặt vì lí do này. Lượng rời khỏi một ô đi vào ô kế bên, nên khối lượng và điện tích được bảo toàn chính xác trên một lưới với mọi kích thước.

## Các sách khác

Schey [@schey2005, Chapters II and III] xây dựng cả hai định lí từ các hộp nhỏ và các vòng nhỏ, với điện trường làm ví dụ. Feynman, Leighton và Sands [@feynman1964, Chapter 3] trình bày hai định lí trong vài trang, với dòng nhiệt. Purcell và Morin [@purcell2013, Chapter 2] dùng định lí divergence cho định luật Gauss. Griffiths [@griffiths2017, Chapter 1] trình bày cả hai định lí ở dạng phác thảo và giải nhiều trường hợp. Boas [@boas2006, Chapter 6] và Riley, Hobson và Bence [@riley2006, Chapter 11] trình bày các định lí với nhiều bài tập.
