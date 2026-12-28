---
title: Ghi chú
source: content/M3-analytical-mechanics/05-central-forces-and-scattering/notes.md
source_hash: "44d7f9fc"
translator: agent:m1ch12
reviewed_by: ""
---

## Lịch sử

::: note {for=history}
Trong *Principia*, Newton đặt câu hỏi lực nào làm một quỹ đạo quay [@newton1687, Quyển I, Mục 9]. Ông chứng minh rằng một quỹ đạo quay với tốc độ đều, giữ nguyên hình dạng, khi thêm một lực $1/r^3$ vào lực giữ nó. Sau đó ông tìm sự quay của một quỹ đạo gần tròn với một lực biến thiên theo một lũy thừa của khoảng cách, tức kết quả của @eq:orb-psi-circle. Ông áp dụng nó cho Mặt Trăng. Lực kéo của Mặt Trời lên Mặt Trăng cho ông một sự quay của đường cận viễn của Mặt Trăng khoảng $1{,}5^\circ$ mỗi tháng. Đó là một nửa con số $3^\circ$ quan sát được, như @exr:orb-moon tìm ra.
:::

::: note {for=history}
Clairaut, d'Alembert và Euler nghiên cứu chuyển động của Mặt Trăng trong những năm 1740. Cả ba chỉ tìm được một nửa sự quay của đường cận viễn của nó. Năm 1747, Clairaut báo cáo với Viện Hàn lâm ở Paris rằng định luật nghịch đảo bình phương phải sai, và ông đề nghị thêm một số hạng nhỏ $1/r^4$ vào lực [@clairaut1749a]. Năm 1749 ông báo với Viện Hàn lâm rằng ông đã tìm ra chỗ sai của mình. Các số hạng bậc hai theo lực kéo của Mặt Trời, mà ông đã bỏ qua, cho nửa còn lại [@clairaut1749b]. Định luật hấp dẫn được giữ vững, và chuyển động của Mặt Trăng trở thành một trong những phép thử tốt nhất của nó.
:::

::: note {for=history}
Bertrand công bố định lí của ông năm 1873, trong một ghi chú ngắn trên tập báo cáo của Viện Hàn lâm ở Paris [@bertrand1873]. Ông muốn biết liệu các định luật Kepler có đủ để xác định định luật lực hay không. Chúng đủ. Nếu mọi quỹ đạo liên kết đều khép kín, và lực chỉ phụ thuộc vào khoảng cách, thì lực hoặc là nghịch đảo bình phương, hoặc là lò xo. Lực lò xo tăng không giới hạn, nên nó không thể giữ các hành tinh, và chỉ còn lại nghịch đảo bình phương.
:::

::: note {for=history}
Le Verrier tìm ra phần còn lại trong sự quay của Sao Thủy năm 1859, khoảng 38 giây cung mỗi thế kỉ [@leverrier1859]. Năm 1846 ông đã tiên đoán Sao Hải Vương từ chuyển động của Sao Thiên Vương, và ông thử lại cùng ý tưởng đó. Ông đề xuất một hành tinh chưa ai thấy nằm bên trong quỹ đạo Sao Thủy, và các nhà thiên văn đã tìm kiếm nó suốt năm mươi năm. Năm 1882, Newcomb nâng phần còn lại lên 43 giây cung mỗi thế kỉ [@newcomb1882]. Tháng 11 năm 1915, Einstein thu được 43 giây cung đó từ thuyết tương đối rộng [@einstein1915]. Trong một bức thư gửi Ehrenfest, ông viết rằng trong mấy ngày liền ông vui sướng đến mức không tự chủ được. Bảng năm 1947 của Clemence, bảng trong @fig:orb-mercury, là phép đếm cẩn thận đã xác nhận kết quả đó bằng các phương pháp của thời bấy giờ.
:::

::: note {for=history}
Năm 1913, Geiger và Marsden kiểm tra nhiều hơn là chỉ góc [@geiger1913]. Số đếm tăng tỉ lệ với bề dày của lá, như @eq:orb-count nói. Khi họ làm chậm các hạt alpha bằng những tấm mica, nó tăng theo nghịch đảo lũy thừa bậc bốn của tốc độ, như $d^2 \propto 1/E^2$ trong @eq:orb-rutherford nói. Từ số hạt alpha bị lệch, họ tìm ra điện tích của hạt nhân vào khoảng một nửa nguyên tử khối, theo đơn vị $e$. Cuối năm đó, phổ tia X của Moseley xác định nó là số hiệu nguyên tử [@moseley1913].
:::

## Đi tiếp về đâu

Chương này đưa hai vật về một, dùng $\ell$ và $E$ để đưa chuyển động về một tọa độ, và tìm hình dạng của quỹ đạo từ phương trình cho $u = 1/r$. Chỉ lực hấp dẫn và lò xo làm mọi quỹ đạo liên kết khép kín. Bất kì lực thêm nhỏ nào cũng làm elip quay, và sự quay của điểm cận nhật Sao Thủy cho thấy các lực thêm của các hành tinh và của thuyết tương đối rộng. Nửa sau cho vật đi vào từ xa và hỏi nó bị lệch hướng bao nhiêu. Tiết diện tán xạ biến góc lệch đó thành một số đếm, và các số đếm của Geiger và Marsden khớp với công thức của Rutherford từ $45^\circ$ đến $150^\circ$ trong phạm vi độ tản 4 phần trăm của chúng. Chương 12 trở lại bài toán Kepler, giải nó bằng phương trình Hamilton-Jacobi, và cho thấy vectơ Runge-Lenz là lí do các quỹ đạo của nó khép kín. R2 rút ra số hạng thêm của thuyết tương đối rộng.

## Các sách khác

Taylor [@taylor2005, Chương 8] trình bày bài toán hai vật, thế năng hiệu dụng, phương trình quỹ đạo và sự quay của một quỹ đạo gần tròn, với nhiều bài tập. Chương 14 của ông trình bày tiết diện tán xạ, công thức Rutherford và hệ phòng thí nghiệm. Goldstein, Poole và Safko [@goldstein2002classical, Chương 3] trình bày phương trình quỹ đạo, một chứng minh của định lí Bertrand và sự quay do thuyết tương đối rộng. Các Mục 3.10 và 3.11 của họ trình bày tán xạ trong hệ quy chiếu khối tâm và trong hệ phòng thí nghiệm. Landau và Lifshitz [@landau1976, Mục 13 đến 15 và 18 đến 20] làm phép đưa về một vật, chuyển động trong trường xuyên tâm và tán xạ trong vài trang. José và Saletan [@jose1998] trình bày lực xuyên tâm và định lí Bertrand bằng ngôn ngữ hình học.
