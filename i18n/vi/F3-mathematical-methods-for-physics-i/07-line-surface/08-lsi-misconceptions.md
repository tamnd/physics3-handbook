---
title: Các quan niệm sai
source: content/F3-mathematical-methods-for-physics-i/07-line-surface/08-lsi-misconceptions.md
source_hash: "6bf7aa09"
translator: agent
reviewed_by: ""
---

Bảy ý sai về tích phân đường và tích phân mặt là phổ biến, kể cả ở những sinh viên tính được chúng. Mỗi ý dưới đây đi kèm với bằng chứng chống lại nó.

::: misconception mis:lsi-longer-more-work (Một tuyến đường dài hơn cần nhiều công chống lại trọng lực hơn)
Công của trọng lực trên một chuyến đi bộ bằng $-mg$ nhân với độ lên cao từ điểm đầu đến điểm cuối, trên mọi tuyến đường (@sec:lsi-conservative). Tuyến đường dài hơn có một lực nhỏ hơn dọc theo mỗi bước, và tích của chúng ra cùng một giá trị. Trong @lab:lsi-two-routes, lối đi dài gấp sáu lần các bậc thang, và hai công của trọng lực khớp nhau đến 0,3 phần trăm (@fig:lsi-lab-results). Trên ngọn đồi mô hình của @fig:lsi-opening, tuyến đường dễ dài gấp bốn lần và cho cùng \qty{-82.4}{kJ}. Tuyến đường dài làm bạn mệt hơn, nhưng đó là công của các cơ của bạn, không phải công của trọng lực.
:::

::: misconception mis:lsi-back-undoes (Đi ngược lại xóa bỏ công của mọi lực)
Với trọng lực, đường về cho công của đường lên với dấu ngược lại, và tổng bằng không (@fig:lsi-misc-sign a). Ma sát luôn tác dụng ngược với chuyển động, nên nó lấy năng lượng trên đường đi và lấy tiếp trên đường về (@sec:lsi-work). Chiếc hộp của @ex:lsi-friction mất \qty{294}{J} trên \qty{5.0}{m} tới B và thêm \qty{294}{J} nữa trên đường về, tổng cộng \qty{-588}{J} (@fig:lsi-misc-sign b). Việc đảo ngược một đường đi chỉ đổi dấu tích phân đường khi lực giữ nguyên tại mỗi điểm.
:::

::: figure fig:lsi-misc-sign {fig=f3-07-misc-sign width=1}
Đi ngược lại không phải lúc nào cũng xóa bỏ công. (a) Một người đi bộ \qty{60}{kg} trên các bậc thang của @lab:lsi-two-routes, cao \qty{24}{m}: trọng lực thực hiện \qty{-14.1}{kJ} trên đường lên và \qty{14.1}{kJ} trên đường xuống, và tổng bằng 0. (b) Chiếc hộp của @ex:lsi-friction, \qty{20}{kg} với $\mu = 0{,}30$, được đẩy \qty{5.0}{m} từ A tới B và trở về. Ma sát (các mũi tên màu nhấn) quay ngược theo chuyển động và thực hiện \qty{-294}{J} mỗi chiều, tổng cộng \qty{-588}{J}.
:::

::: misconception mis:lsi-straight-lines (Một vòng gồm các đoạn thẳng không có lưu số)
Lưu số đo cách trường chạy dọc theo vòng, không đo cách vòng uốn cong (@sec:lsi-circulation). Trong dòng chảy trượt của @exr:lsi-shear, nước chảy thẳng dọc theo bờ, và vòng vuông có bốn cạnh thẳng. Cạnh trên, trong vùng nước chảy nhanh hơn, cho \qty{-0.80}{m^2/s}, và các cạnh khác cho không, nên lưu số bằng \qty{-0.80}{m^2/s}. Một bánh guồng nhỏ trong dòng chảy này quay, dù không có nước nào chảy theo một vòng tròn. Điều ngược lại cũng đúng: vòng $C_2$ của @fig:lsi-wire-loops cong, trong một trường đi vòng quanh dây dẫn, và lưu số của nó bằng không.
:::

::: misconception mis:lsi-test-enough (Một trường qua được phép kiểm tra thì có thế)
Phép kiểm tra $\partial F_y/\partial x - \partial F_x/\partial y = 0$ của @sec:lsi-conservative là cần để có thế. Nó chỉ đủ trên một miền không có lỗ. Trường quanh một dây dẫn (@ex:lsi-wire-test) qua được phép kiểm tra tại mọi điểm trừ chính dây dẫn, và nó vẫn cho $2\pi$ quanh mỗi vòng đi một lần quanh dây dẫn. Vậy nó không có thế trên mặt phẳng bỏ đi dây dẫn. Trên một miền không bao quanh dây dẫn, như một nửa mặt phẳng, nó có thế: góc quanh dây dẫn.
:::

::: misconception mis:lsi-flux-area (Thông lượng qua một mặt bằng trường nhân với diện tích của mặt)
Thông lượng $FA$ chỉ đúng khi trường đều và gặp mặt theo hướng chính diện (@sec:lsi-flux). Với một mặt phẳng nghiêng góc $\theta$, thông lượng bằng $FA\cos\theta$, trường nhân với diện tích mà dòng chảy thấy (@fig:lsi-tilted-frame). Một khung quay nghiêng hẳn sang một bên không cho nước nào đi qua, dù diện tích của nó là bao nhiêu. Thông lượng cũng có dấu, do việc chọn pháp tuyến quyết định (@fig:lsi-normal). Một chiếc ô hứng nhiều mưa nhất khi pháp tuyến của nó hướng vào mưa như bạn thấy (@ex:lsi-umbrella), không phải khi nó nằm ngang.
:::

::: misconception mis:lsi-zero-flux (Thông lượng bằng không nghĩa là không có trường trên mặt)
Thông lượng bằng không qua một mặt kín nói rằng trường đi vào bao nhiêu thì đi ra bấy nhiêu (@sec:lsi-curved). Trong @fig:lsi-closed-surfaces b, điện tích nằm ngoài hình lập phương, và trường khác không ở mọi điểm trên nó. Các đường sức gặp hình lập phương đi vào ở một phía và đi ra ở phía kia, và tổng thông lượng bằng 0. Tương tự, một mặt phẳng dọc theo một trường đều có thông lượng bằng không, với trường có mặt trên toàn bộ mặt. Để tìm trường trên một mặt, bạn cần nhiều hơn thông lượng của nó.
:::

::: misconception mis:lsi-more-fixes (Nhiều điểm định vị hơn cho chiều dài vết đường đi tốt hơn)
Với các điểm định vị có nhiễu, một bước ngắn hơn cho sai số chiều dài lớn hơn, theo @eq:lsi-length-bias (@sec:lsi-paths-data). @fig:lsi-misc-fixes cho thấy trung bình của 20 bản ghi mô phỏng của chuyến đi bộ lên Núi Bà Đen, mà các điểm thật cho \qty{2.98}{km}. Với một điểm định vị mỗi giây, chiều dài là \qty{4.88}{km}, dài quá 64 phần trăm. Một điểm định vị mỗi \qty{10}{s} cho \qty{3.15}{km}, mỗi \qty{60}{s} cho \qty{3.00}{km}, và mỗi \qty{300}{s} cho \qty{2.95}{km}, khi các bước dài bắt đầu cắt qua các khúc quanh. Khoảng cách tốt nhất đủ dài để che nhiễu và đủ ngắn để bám theo tuyến đường.
:::

::: figure fig:lsi-misc-fixes {fig=f3-07-misc-fixes width=1}
Nhiều điểm định vị hơn cho một vết đường đi dài hơn, không tốt hơn. (a) Chiều dài của vết đường đi theo thời gian $\Delta t$ giữa hai điểm định vị, trên thang logarit. Các điểm định vị (màu nhấn) là trung bình của 20 bản ghi GPS mô phỏng của chuyến đi bộ ở @sec:lsi-paths-data, và độ phân tán của 20 bản ghi nhỏ hơn các chấm. Các điểm thật (màu mực) cho \qty{2.98}{km} đến \qty{60}{s}, và ít hơn ở \qty{300}{s}. (b) Hai phút của chuyến đi bộ: tuyến đường thật (xám), các điểm định vị mỗi giây (màu nhấn), đi zíc zắc quanh nó, và các điểm định vị mỗi \qty{30}{s} (màu mực), bám theo nó.
:::
