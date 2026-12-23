---
title: Các quan niệm sai
source: content/F3-mathematical-methods-for-physics-i/07-line-surface/08-lsi-misconceptions.md
source_hash: "38aa957e"
translator: agent
reviewed_by: ""
---

Bảy ý sau đây rất dễ tin, và cả những sinh viên tính được mọi tích phân của chương này vẫn tin một vài ý. Trước khi đọc phần giải thích của mỗi ý, hãy thử nói xem nó sai ở đâu.

::: misconception mis:lsi-longer-more-work (Một tuyến đường dài hơn cần nhiều công chống lại trọng lực hơn)
Công của trọng lực trên một chuyến đi bộ bằng $-mg$ nhân với độ lên cao từ điểm đầu đến điểm cuối, trên mọi tuyến đường (@sec:lsi-conservative). Trên tuyến đường dài hơn, thành phần của lực dọc theo mỗi bước nhỏ hơn, và công tính ra vẫn như nhau. Trong @lab:lsi-two-routes, lối đi dài gấp sáu lần các bậc thang, và hai công của trọng lực khớp nhau đến 0,3 phần trăm (@fig:lsi-lab-results). Trên ngọn đồi mô hình của @fig:lsi-opening, tuyến đường thoải dài gấp bốn lần và cho cùng công \qty{-82.4}{kJ}. Tuyến đường dài đúng là làm bạn mệt hơn, nhưng đó là do công của cơ bắp, không phải công của trọng lực.
:::

::: misconception mis:lsi-back-undoes (Đi ngược trở lại thì công của mọi lực đều bị xóa)
Công của trọng lực trên đường về bằng công trên đường lên với dấu ngược lại, và tổng bằng không (@fig:lsi-misc-sign a). Lực ma sát luôn ngược chiều chuyển động, nên nó lấy năng lượng trên đường đi và lấy tiếp trên đường về (@sec:lsi-work). Trong @ex:lsi-friction, ma sát lấy \qty{294}{J} trên \qty{5.0}{m} tới B và lấy thêm \qty{294}{J} trên đường về, nên công của nó tổng cộng là \qty{-588}{J} (@fig:lsi-misc-sign b). Khi bạn đi ngược lại một đường đi, tích phân đường chỉ đổi dấu nếu lực tại mỗi điểm vẫn như cũ.
:::

::: figure fig:lsi-misc-sign {fig=f3-07-misc-sign width=1}
Đi ngược trở lại không phải lúc nào cũng xóa được công. (a) Một người đi bộ \qty{60}{kg} trên các bậc thang của @lab:lsi-two-routes, cao \qty{24}{m}: trọng lực thực hiện \qty{-14.1}{kJ} trên đường lên và \qty{14.1}{kJ} trên đường xuống, và tổng bằng 0. (b) Chiếc hộp của @ex:lsi-friction, \qty{20}{kg} với $\mu = 0{,}30$, được đẩy \qty{5.0}{m} từ A tới B và trở về. Lực ma sát (các mũi tên màu nhấn) đổi chiều theo chuyển động và thực hiện \qty{-294}{J} mỗi chiều, tổng cộng \qty{-588}{J}.
:::

::: misconception mis:lsi-straight-lines (Một vòng gồm các đoạn thẳng không có lưu số)
Lưu số cho biết trường chạy dọc theo vòng như thế nào, không cho biết vòng cong ra sao (@sec:lsi-circulation). Trong dòng chảy trượt của @exr:lsi-shear, nước chảy thẳng dọc theo bờ, và vòng vuông có bốn cạnh thẳng. Cạnh trên, trong vùng nước chảy nhanh hơn, cho \qty{-0.80}{m^2/s}, còn trên các cạnh khác tích phân bằng không, nên lưu số bằng \qty{-0.80}{m^2/s}. Một bánh xe cánh gạt nhỏ đặt trong dòng chảy này sẽ quay, dù không có chỗ nào nước chảy theo vòng tròn. Cũng có trường hợp ngược lại: vòng $C_2$ của @fig:lsi-wire-loops là vòng cong, nằm trong một trường đi vòng quanh dây dẫn, mà lưu số vẫn bằng không.
:::

::: misconception mis:lsi-test-enough (Một trường qua được phép thử thì có thế)
Phép thử $\partial F_y/\partial x - \partial F_x/\partial y = 0$ của @sec:lsi-conservative là điều kiện cần để có thế, nhưng chỉ là điều kiện đủ trên một miền không có lỗ. Trường quanh một dây dẫn (@ex:lsi-wire-test) qua được phép thử tại mọi điểm trừ chính dây dẫn. Vậy mà nó vẫn cho $2\pi$ quanh mỗi vòng đi một lần quanh dây dẫn, nên nó không có thế trên mặt phẳng đã bỏ đi dây dẫn. Trên một miền không bao quanh dây dẫn, chẳng hạn một nửa mặt phẳng, nó có thế: đó là góc quanh dây dẫn.
:::

::: misconception mis:lsi-flux-area (Thông lượng qua một mặt bằng trường nhân với diện tích của mặt)
Công thức $FA$ chỉ đúng khi trường đều và vuông góc với mặt (@sec:lsi-flux). Với một mặt phẳng có pháp tuyến hợp với trường một góc $\theta$, thông lượng bằng $FA\cos\theta$. Đó là trường nhân với phần diện tích mà bạn thấy khi nhìn dọc theo trường (@fig:lsi-tilted-frame). Nếu cạnh khung hướng vào dòng chảy, không có nước đi qua, dù khung rộng bao nhiêu. Thông lượng còn có dấu, tùy vào pháp tuyến được chọn (@fig:lsi-normal). Một chiếc ô hứng nhiều mưa nhất khi quay mặt về phía mưa tới bạn (@ex:lsi-umbrella), không phải khi nằm ngang.
:::

::: misconception mis:lsi-zero-flux (Thông lượng bằng không nghĩa là không có trường trên mặt)
Thông lượng qua một mặt kín bằng không nghĩa là trường đi vào bao nhiêu thì đi ra bấy nhiêu (@sec:lsi-curved). Trong @fig:lsi-closed-surfaces b, điện tích nằm ngoài hình lập phương, và trường khác không ở mọi điểm trên mặt của hình đó. Các đường sức gặp hình lập phương đi vào ở một phía và đi ra ở phía kia, và tổng thông lượng bằng 0. Tương tự, một mặt phẳng nằm dọc theo một trường đều có thông lượng bằng không, dù tại mọi điểm của mặt đều có trường. Thông lượng là một con số cho cả mặt, nên nó không cho biết trường tại từng điểm.
:::

::: misconception mis:lsi-more-fixes (Càng nhiều điểm định vị thì chiều dài đo được càng đúng)
Với các điểm định vị có nhiễu, bước càng ngắn thì sai số chiều dài càng lớn, theo @eq:lsi-length-bias (@sec:lsi-paths-data). Các điểm thật của chuyến đi bộ lên Núi Bà Đen cho \qty{2.98}{km}, và @fig:lsi-misc-fixes cho thấy trung bình của 20 bản ghi mô phỏng của chuyến đi này. Với một điểm định vị mỗi giây, chiều dài là \qty{4.88}{km}, dư 64 phần trăm. Một điểm định vị mỗi \qty{10}{s} cho \qty{3.15}{km}, mỗi \qty{60}{s} cho \qty{3.00}{km}, và mỗi \qty{300}{s} cho \qty{2.95}{km}, khi các bước dài bắt đầu cắt qua các khúc quanh. Khoảng cách tốt nhất là đủ dài để lấn át nhiễu và đủ ngắn để bám theo tuyến đường.
:::

::: figure fig:lsi-misc-fixes {fig=f3-07-misc-fixes width=1}
Nhiều điểm định vị hơn cho vết đường đi dài hơn, chứ không đúng hơn. (a) Chiều dài của vết đường đi theo thời gian $\Delta t$ giữa hai điểm định vị, trên thang logarit. Các điểm định vị (màu nhấn) là trung bình của 20 bản ghi GPS mô phỏng của chuyến đi bộ ở @sec:lsi-paths-data, và độ phân tán của 20 bản ghi nhỏ hơn các chấm. Các điểm thật (màu mực) cho \qty{2.98}{km} đến \qty{60}{s}, và ít hơn ở \qty{300}{s}. (b) Hai phút của chuyến đi bộ: tuyến đường thật (xám), các điểm định vị mỗi giây (màu nhấn), đi ngoằn ngoèo quanh tuyến đường, và các điểm định vị mỗi \qty{30}{s} (màu mực), bám theo tuyến đường.
:::
