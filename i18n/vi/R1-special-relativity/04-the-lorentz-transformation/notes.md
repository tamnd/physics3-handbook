---
title: Ghi chú
source: content/R1-special-relativity/04-the-lorentz-transformation/notes.md
source_hash: "3e8f0caa"
translator: agent
reviewed_by: ""
---

## Lịch sử

::: note {for=history}
Năm 1895, Lorentz đưa vào một "thời gian địa phương", $t - vx/c^2$. Đối với ông, đó là một công cụ tính toán cho các vật chuyển động trong ête, không phải thời gian của một đồng hồ nào. Năm 1904, ông đưa ra phép biến đổi đầy đủ, đúng tới mọi bậc của $v/c$, để các phương trình Maxwell giữ nguyên dạng trong một hệ quy chiếu chuyển động [@lorentz1904]. Joseph Larmor đã viết ra cùng các phương trình ấy vào năm 1900.
:::

::: note {for=history}
Poincaré đặt tên cho các phép biến đổi này. Trong một bài báo viết năm 1905 và in năm 1906, ông chứng minh rằng chúng lập thành một nhóm [@poincare1906]. Hai phép biến đổi nối tiếp nhau cho một phép biến đổi thứ ba, như @der:lrt-two-boosts cho thấy với các phép chuyển hệ dọc theo một đường thẳng. Ông cũng tìm ra rằng đại lượng trong @eq:lrt-invariant, khi thêm $y$ và $z$, như nhau trong mọi hệ quy chiếu.
:::

::: note {for=history}
Năm 1905, Einstein suy ra phép biến đổi từ hai tiên đề của ông và các đồng hồ của @sec:pst-synchronising [@einstein1905d]. Thời gian $t'$ của ông là số chỉ của các đồng hồ thuộc hệ quy chiếu chuyển động. Đó là bước mà Lorentz và Poincaré chưa bước tới. Cách suy ra trong @sec:lrt-derivation theo tinh thần của ông, với ít bước hơn.
:::

::: note {for=history}
Năm 1910, Ignatowsky chứng minh rằng nguyên lí tương đối, cùng với tính như nhau của mọi chỗ, mọi thời điểm và mọi phương, chỉ để lại hai loại phép biến đổi [@ignatowsky1910]. Một là phép biến đổi Galilei. Loại kia là phép biến đổi Lorentz với một tốc độ cố định nào đó thay cho $c$. Thí nghiệm phải quyết định loại nào, và tốc độ ánh sáng trả lời câu hỏi ấy. Các tác giả về sau đã lấp những chỗ hổng trong lập luận của ông.
:::

::: note {for=history}
Fresnel đề xuất sự kéo theo trong một bức thư gửi Arago, in năm 1818 [@fresnel1818]. Arago đã thấy rằng một lăng kính làm lệch ánh sáng của một ngôi sao một góc như nhau, dù Trái Đất chuyển động qua ête theo chiều nào. Fresnel muốn giải thích điều này. Câu trả lời của ông là một vật chỉ kéo theo phần ête dư ra bên trong nó. Điều đó cho phần $1 - 1/n^2$ của tốc độ của vật, tức hệ số của @eq:lrt-drag.
:::

::: note {for=history}
Fizeau báo cáo thí nghiệm của ông với Viện Hàn lâm Khoa học Pháp ngày 29 tháng 9 năm 1851 [@fizeau1851]. Mọi con số của ông trong @sec:lrt-fizeau-lab đều lấy từ bài báo in trong *Comptes rendus*, tập 33. Các ống và dòng chảy ở trang 352. Các độ dịch 0,23; 0,46; 0,92 và 0,40 vân ở trang 353, còn phép thử với không khí chuyển động ở trang 354. Bộ dữ liệu `fizeau-1851` lưu các giá trị này cùng số trang, và chương trình của nó kiểm tra bản quét mà chúng được đọc ra. Fizeau chỉ cho trung bình của mười chín lần quan sát, nên không biết độ tản mát của chúng.
:::

::: note {for=history}
Năm 1886, Michelson và Morley lặp lại thí nghiệm với các ống rộng hơn, dài hơn và một giao thoa kế tốt hơn [@michelson1886]. Họ đo tốc độ của nước trên trục ống, nơi ánh sáng đi qua, và thấy nó bằng 1,165 lần tốc độ trung bình. Kết quả của họ là $f = 0{,}434 \pm 0{,}02$, so với 0,437 theo công thức của Fresnel. Họ kết luận rằng kết quả của Fizeau là đúng, và ête không bị chuyển động của nước làm xáo động.
:::

::: note {for=history}
Suốt nửa thế kỉ, sự kéo theo được hiểu như một tính chất của ête. Năm 1907, Max Laue chỉ ra trong hai trang rằng nó suy ra từ phép cộng vận tốc của Einstein, hoàn toàn không cần ête [@laue1907]. Bước của ông chính là bước của @der:lrt-drag. Cộng $c/n$ trong hệ quy chiếu của nước với tốc độ của nước, rồi giữ bậc nhất theo $w$.
:::

## Đi tiếp về đâu

Phép biến đổi Lorentz là công cụ của toàn bộ phần còn lại của tập sách. Chương 5 vẽ nó thành một cặp trục nghiêng trên giản đồ không thời gian, và gọi đại lượng $c^2t^2 - x^2$ là khoảng không thời gian. Chương 6 cộng dồn thời gian dọc theo một đường thế giới. Chương 7 viết ma trận $4 \times 4$ đầy đủ và lấy tọa độ của một sự kiện làm ví dụ đầu tiên về một vectơ bốn chiều. Năng lượng và động lượng biến đổi theo cùng ma trận ấy ở Chương 8. Chương 10 gặp lại hệ số $\gamma(1 - \beta)$ của các tia sáng trong hiệu ứng Doppler. Chương 11 biến đổi điện trường và từ trường, và lực từ hóa ra là lực điện nhìn từ một hệ quy chiếu chuyển động. Phép cộng vận tốc trở lại ở Chương 7. Ở đó vận tốc bốn chiều của một vật biến đổi theo cùng ma trận với tọa độ, và @eq:lrt-add suy ra từ đó. Công thức cho vận tốc theo phương ngang với chuyển động cho hiện tượng quang sai của ánh sáng sao ở Chương 10. Trên các giản đồ của Chương 5, các trục của một hệ quy chiếu chuyển động được chia độ bằng các hypebol. Độ nhanh đo xem các trục đã quay đi bao xa dọc theo một hypebol. Tên lửa của @sec:lrt-rapidity trở lại ở Chương 12, nơi các đồng hồ ở đầu và ở đuôi tên lửa chạy với nhịp khác nhau.

## Các sách khác

Taylor và Wheeler [@taylor1992] suy ra phép biến đổi từ khoảng không thời gian và đưa ra nhiều ví dụ có lời giải với tên lửa và phòng thí nghiệm. Morin [@morin2017] trình bày ba cách suy ra phép biến đổi, và đối chiếu từng hiệu ứng của Chương 3 với nó. French [@french1968] theo dõi lịch sử từ Lorentz tới Einstein. Rindler [@rindler1991] trình bày cẩn thận phép biến đổi và nhóm của nó, và suy ra nó mà không cần tiên đề thứ hai. Về phép cộng vận tốc và độ nhanh, Taylor và Wheeler dùng độ nhanh ngay từ đầu và gọi nó là tham số vận tốc. Morin giải nhiều bài toán bằng độ nhanh và với tên lửa có gia tốc riêng không đổi. Rindler cộng vận tốc trong ba chiều và suy ra sự kéo theo của Fresnel trong vài dòng.
