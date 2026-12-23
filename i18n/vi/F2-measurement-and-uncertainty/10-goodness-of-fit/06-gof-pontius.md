---
title: Một cảm biến lực
source: content/F2-measurement-and-uncertainty/10-goodness-of-fit/06-gof-pontius.md
source_hash: "2821325e"
translator: agent
reviewed_by: ""
---

Một cảm biến lực biến một lực thành một số đọc điện, và nhà sản xuất hiệu chuẩn nó bằng cách treo các tải đã biết và ghi lại đáp ứng. Bộ dữ liệu Pontius của NIST chứa một lần hiệu chuẩn như thế, 40 số đọc trong hai lượt đo qua 20 tải từ 150 000 đến 3 000 000 [@nist-strd-pontius]. Tệp không nêu đơn vị cho tải $x$ hay đáp ứng $y$. Đáp ứng tăng từ 0,110 đến 2,168, và đồ thị của nó trông thẳng. Có thật vậy không?

## Đường thẳng và đường bậc hai

Tệp không cho độ bất định của từng số đọc, nhưng hai lượt đo cho ta một độ bất định. Ở mỗi tải, hai số đọc chỉ khác nhau do độ tản của cảm biến. Một nửa bình phương hiệu của một cặp ước lượng phương sai, và 20 cặp gộp lại cho độ lệch chuẩn của sai số thuần túy
$$ s_\mathrm{pe} = \sqrt{\frac{1}{20} \sum_{k=1}^{20} \frac{(y_{k,1} - y_{k,2})^2}{2}} = 2.147 \times 10^{-4} , $$ {#eq:gof-pure-error}
với 20 bậc tự do. Nó giả định rằng độ tản như nhau ở mọi tải và hai lượt đo không có chung độ trôi nào. Ta lấy $u(y_i) = s_\mathrm{pe}$ cho mọi số đọc. Bản thân $u$ này có độ bất định khoảng $1/\sqrt{2 \times 20}$, tức 16 phần trăm, nên mọi $\chi^2$ tính với nó có độ bất định khoảng 32 phần trăm. Mức đó nhỏ hơn nhiều so với các chênh lệch dưới đây.

Đường thẳng không trọng số để lại các phần dư tới 0,0043, tức 19,9 lần $s_\mathrm{pe}$ (@fig:gof-pontius). Chúng tạo thành một hình vòm, âm ở hai đầu và dương ở giữa, và mỗi lượt đo vẽ lại cùng một hình vòm. Vậy $\chi^2 = 3885$ cho $\nu = 38$. Theo thứ tự trong tệp, các dấu tạo thành 5 loạt trong khi kì vọng là 20,2. Xác suất có từ 5 loạt trở xuống là $1{,}1 \times 10^{-7}$.

::: figure fig:gof-pontius {fig=f2-10-pontius width=1}
Bộ dữ liệu Pontius của NIST, 40 số đọc của một cảm biến lực trong hai lượt đo qua 20 tải, theo đơn vị của tệp. (a) Đáp ứng $y$ theo tải $x$ từ 150 000 đến 3 000 000, cùng đường thẳng và đường bậc hai, hai đường trông như nhau ở thang này. (b) Các phần dư của đường thẳng theo đơn vị $s_\mathrm{pe}$, theo $x$: lượt 1 (hình tròn) và lượt 2 (hình vuông) vẽ cùng một hình vòm, từ $-19{,}9$ ở tải thấp nhất lên khoảng $+11$ rồi trở lại $-19{,}4$ ở tải cao nhất; $\chi^2 = 3885$ cho $\nu = 38$. (c) Các phần dư của đường bậc hai theo đơn vị $s_\mathrm{pe}$: tản trong khoảng $\pm 2{,}1$, không theo dạng nào; $\chi^2 = 33{,}8$ cho $\nu = 37$.
:::

::: example ex:gof-pontius (Số hạng bậc hai của cảm biến lực)
Thêm số hạng $Cx^2$ vào đường thẳng. Tìm $\Delta\chi^2$ và $C$, rồi so phép khớp với các giá trị được chứng nhận của NIST.

*Ước lượng.* Đường thẳng lệch 20 lần $s_\mathrm{pe}$ ở hai đầu. Một đường cong xóa được độ lệch đó sẽ hạ $\chi^2$ xuống khoảng $\nu$, nên $\Delta\chi^2$ phải cỡ hàng nghìn.

*Giải.* Đường bậc hai không trọng số cho $\chi^2 = 33{,}8$ với $\nu = 37$, nên $\Delta\chi^2 = 3885 - 33{,}8 = 3852$ cho một tham số thêm vào. Số hạng khớp được là $C = -3{,}1608 \times 10^{-15}$. Độ bất định $u(C) = 0{,}0487 \times 10^{-15}$ của nó đến từ độ tản quanh đường bậc hai, $s = 2{,}052 \times 10^{-4}$. Tỉ số $C/u(C)$ bằng $-65$. Khi thay $s$ bằng $u = s_\mathrm{pe}$, tỉ số này bằng $-62{,}1$, và bình phương của nó là $\Delta\chi^2$, như @sec:gof-model-choice đã nói.

*Kiểm tra.* Chương trình của chương này lặp lại bảy giá trị được chứng nhận, gồm ba tham số, các độ lệch chuẩn của chúng và $s$, tới 11 chữ số hoặc hơn. Xác suất có khi bình phương từ 33,8 trở lên với $\nu = 37$ là 0,62, và các phần dư có 19 loạt trong khi kì vọng là 20,6.

*Ý nghĩa.* Cảm biến không tuyến tính. Ở tải cao nhất, số hạng bậc hai bằng 1,3 phần trăm số đọc, và ở giữa, đường cong võng 0,0064 dưới dây cung của nó. Độ võng ấy nhỏ với mắt thường nhưng bằng 30 lần $s_\mathrm{pe}$. Một phép hiệu chuẩn bằng đường thẳng sẽ đọc sai đáp ứng gần giữa và gần hai đầu tới 20 lần độ tản. Đường bậc hai qua được cả hai phép kiểm tra của chương này, $\chi^2$ và các loạt.
:::

Hai nhận xét giữ cho kết luận này trung thực. Thứ nhất, đường cong đến từ cảm biến chứ không từ một định luật vật lí, nên đường bậc hai là một đường hiệu chuẩn chứ không phải một lí thuyết. Số hạng bậc ba sẽ là phép kiểm tra tiếp theo, và @exr:gof-pontius-cubic thử nó. Thứ hai, các giá trị được chứng nhận kiểm tra phần số học của chương trình, như bộ Norris đã làm ở @sec:lsq-millikan. Quyết định chọn đường thẳng hay đường bậc hai đến từ $\chi^2$ và các phần dư, những thứ NIST không chứng nhận.

::: check chk:gof-pontius
1. Vì sao hai lượt đo của Pontius cho được độ bất định của từng số đọc khi tệp không nêu độ bất định nào?
2. Đường bậc hai có $s = 2{,}052 \times 10^{-4}$, còn sai số thuần túy là $s_\mathrm{pe} = 2{,}147 \times 10^{-4}$. Hai giá trị này có phù hợp không, và điều đó nói gì về mô hình?
:::
