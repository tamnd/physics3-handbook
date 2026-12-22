---
title: Ghi chú
source: content/F3-mathematical-methods-for-physics-i/08-integral-theorems/notes.md
source_hash: "046df6e9"
translator: agent
reviewed_by: ""
---

## Lịch sử

::: note {for=history}
Lagrange và Gauss đã biến các tích phân thể tích thành các tích phân mặt trong những trường hợp riêng, Gauss vào năm 1813 cho lực hút của một ellipsoid. Mikhail Ostrogradsky chứng minh định lí divergence ở dạng tổng quát vào năm 1826 [@katz1979], và George Green dùng nó trong tiểu luận năm 1828 của ông về điện và từ [@green1828]. William Thomson, sau này là Lord Kelvin, viết định lí mà ta gọi là định lí Stokes trong một lá thư gửi George Gabriel Stokes vào tháng 7 năm 1850. Stokes đưa định lí này vào đề thi Giải thưởng Smith ở Cambridge năm 1854, và từ đó nó mang tên ông [@katz1979]. Maxwell đã dự kì thi đó. Sau này ông thêm vào định luật Ampère số hạng của điện trường biến thiên, như trong @exr:ith-capacitor, và nhờ đó các định luật phù hợp với phương trình liên tục [@maxwell1865]. Các từ divergence và rôta (curl) là của Maxwell và Clifford, các kí hiệu $\nabla\cdot$ và $\nabla\times$ là của Gibbs, và kí hiệu $\nabla$ là của Hamilton [@crowe1967]. Chưa tìm thấy từ tích nào. Năm 1982, một vòng siêu dẫn đã ghi được một tín hiệu có thể là của đơn cực từ [@cabrera1982], và từ đó đến nay chưa có tín hiệu nào được xác nhận (@sec:bsv-differential).
:::

## Đi tiếp về đâu

Chương 9 viết divergence và rôta trong các tọa độ trụ và cầu, từ thông lượng ra khỏi một hộp cong và lưu số quanh một vòng cong, như trong @sec:ith-gauss-theorem và @sec:ith-stokes-theorem. Chương đó cũng chứng tỏ rằng $\nabla^2(1/r) = 0$ ngoài gốc tọa độ, tức là trường $\mathbf{r}/r^3$ ở một dạng khác. E1 dùng định luật Gauss, Ampère và Faraday ở cả hai dạng; Chương 12 của E1 thêm dòng điện dịch và viết bốn định luật cùng nhau.

## Chứng minh và Lean

Math 3.0 cho chứng minh của các định lí mà chương này trình bày bằng các hộp và các vòng. Định lí Green ở math3:N2, Chương 13, còn định lí Stokes và định lí divergence trong không gian ở math3:N2, Chương 15. Cả hai là các trường hợp của một định lí về các dạng vi phân, $\int_{\partial M} \omega = \int_M \mathrm{d}\omega$, ở math3:N2, Chương 16, và ở math3:G4 trên các đa tạp.

Kế hoạch của tập này nêu ba mục tiêu Lean cho chương. Mục tiêu thứ nhất là định lí divergence trên một hộp, mà Mathlib có dưới tên `integral_divergence_of_hasFDerivWithinAt_off_countable`, với hình lập phương của @sec:ith-gauss-theorem làm phép kiểm tra. Mục tiêu thứ hai là định lí Green trên một hình chữ nhật, trường hợp phẳng của định lí Stokes. Mục tiêu thứ ba là phương trình liên tục suy từ định lí divergence trên các hộp, cho một khối lượng riêng và một dòng trơn. Chưa có nhãn nào của chương này được gắn với một khai báo Lean. Các định lí trên mặt cong chưa có trong Mathlib ở phiên bản được ghim, nên @thm:ith-divergence và @thm:ith-stokes mang `lean="none: ..."` và để chứng minh của chúng cho math3:N2.

## Một định lí đúng trên một lưới

Lập luận về các hộp nhỏ là chính xác với một tổng trên một lưới. Các mặt bên trong triệt tiêu theo từng cặp, nên thông lượng của các ô cộng lại bằng thông lượng ra khỏi các mặt ngoài đến chữ số cuối cùng. Gói Go `examples/F3/cubeflux` cho thấy điều đó trên một hình lập phương, và các phép thử của gói kiểm tra nó. Chỉ bước đi từ thông lượng của một ô đến divergence nhân với thể tích của ô là một phép gần đúng, với sai số giảm theo bình phương của bước lưới. Vì lí do này, nhiều chương trình tính chất lưu và trường làm việc với thông lượng qua các mặt của những thể tích hữu hạn. Lượng rời khỏi một ô sẽ đi vào ô kế bên, nên khối lượng và điện tích được bảo toàn chính xác trên mọi lưới.

## Các sách khác

Schey [@schey2005, Chapters II and III] xây dựng cả hai định lí từ các hộp nhỏ và các vòng nhỏ, với điện trường làm ví dụ. Feynman, Leighton và Sands [@feynman1964, Chapter 3] trình bày hai định lí trong vài trang, với dòng nhiệt. Purcell và Morin [@purcell2013, Chapter 2] dùng định lí divergence cho định luật Gauss. Griffiths [@griffiths2017, Chapter 1] trình bày cả hai định lí ở dạng phác thảo và giải nhiều trường hợp. Boas [@boas2006, Chapter 6] và Riley, Hobson và Bence [@riley2006, Chapter 11] trình bày các định lí với nhiều bài tập.
