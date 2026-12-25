---
title: Hiệu ứng Zeeman
source: content/Q1-modern-physics/10-space-quantization/06-stg-zeeman.md
source_hash: "63c74655"
translator: agent
reviewed_by: ""
---

Từ trường một tesla không đủ để xếp thẳng hàng các nam châm nguyên tử (@ex:stg-thermal), nhưng nó làm năng lượng của chúng dịch đi cỡ $\mu_\mathrm{B}B$. Độ dịch $\qty{6e-5}{eV}$ quá nhỏ để thấy được ở một nguyên tử riêng lẻ. Ánh sáng do nguyên tử phát ra lại cho thấy nó, vì một vạch phổ đo hiệu hai mức năng lượng với độ chính xác rất cao. Mục này đọc ra sự lượng tử hoá không gian từ màu của ánh sáng, hai mươi sáu năm trước thí nghiệm của Gerlach và Stern.

## Các mức năng lượng trong từ trường

Một mức có số lượng tử quỹ đạo $l$ thì mômen từ của nó có $2l + 1$ cách định hướng, với $\mu_z = -m_l\mu_\mathrm{B}$ (@eq:stg-muz-orbit). Trong từ trường $B$ hướng theo $z$, mỗi cách định hướng có năng lượng riêng, $U = -\mu_zB$. Mức tách thành $2l + 1$ mức con cách đều nhau,
$$
E = E_0 + m_l\,\mu_\mathrm{B}B, \qquad m_l = -l, \ldots, l.
$$ {#eq:stg-zeeman-levels}
Sự tách các vạch phổ trong từ trường gọi là **hiệu ứng Zeeman**. Khi nguyên tử chuyển từ mức này xuống mức khác, nó phát ra một photon mang hiệu năng lượng hai mức. Không phải cặp mức con nào cũng phát sáng. Với các vạch mạnh của nguyên tử, $m_l$ của mức con trên trừ $m_l$ của mức con dưới bằng $0$ hoặc $\pm 1$. Q2 sẽ suy ra quy tắc này; ở đây ta lấy nó từ các phổ.

Xét một vạch mà các mức của nó không có mômen từ spin, vì spin của các electron cộng lại bằng không. Khi đó cả hai mức đều theo @eq:stg-zeeman-levels với cùng một khoảng cách. Mọi bước nhảy có cùng độ thay đổi của $m_l$ đều có cùng năng lượng, dù hai mức con là những mức nào. Một vạch trở thành ba vạch, ở các năng lượng $E_\mathrm{ph}$ và $E_\mathrm{ph} \pm \mu_\mathrm{B}B$. Đó là hiệu ứng Zeeman thường. Theo tần số, ba vạch cách nhau
$$
\Delta f = \frac{\mu_\mathrm{B}B}{h} = \frac{eB}{4\pi m_\mathrm{e}}
$$ {#eq:stg-zeeman-df}
tức $\qty{14.0}{GHz}$ trong từ trường $\qty{1}{T}$, với mọi vạch của mọi nguyên tử. Theo bước sóng, độ dịch là $\Delta\lambda = \lambda^2\Delta f/c$, nên
$$
\Delta\lambda = \frac{eB\lambda^2}{4\pi m_\mathrm{e}c}.
$$ {#eq:stg-zeeman-dl}

Vạch đỏ của cadmi ở $\qty{643.847}{nm}$ là một vạch như thế [@kramida2026]. Mức trên của nó có $l = 2$ với năm mức con, mức dưới có $l = 1$ với ba mức con. Trong mười lăm cặp, chín cặp tuân theo quy tắc, và chúng chia thành ba nhóm, mỗi nhóm ba bước nhảy cùng một năng lượng, @fig:stg-zeeman-levels. Nhìn vuông góc với từ trường, cả ba vạch đều phân cực thẳng. Nhìn dọc theo từ trường, vạch giữa biến mất, còn hai vạch ngoài phân cực tròn theo hai chiều ngược nhau.

::: figure fig:stg-zeeman-levels {fig=q1-10-zeeman-levels width=1 interactive=zeeman-split}
Hiệu ứng Zeeman thường của vạch đỏ cadmi, $\qty{643.847}{nm}$. (a) Trong từ trường, các mức $l = 2$ và $l = 1$ tách thành năm và ba mức con với khoảng cách $\mu_\mathrm{B}B$, @eq:stg-zeeman-levels. Chín bước nhảy mà quy tắc cho $m_l$ cho phép chỉ cho ba năng lượng. (b) Vạch tách thành ba vạch cách nhau $\Delta\lambda$, @eq:stg-zeeman-dl. Các nhãn ghi $m_l$ của mức con trên trừ $m_l$ của mức con dưới. Khoảng cách được vẽ lớn hơn thực tế rất nhiều. Bản động cho bạn tăng từ trường và xem các mức và các vạch tách xa nhau.
:::

::: example ex:stg-zeeman-500 (Vạch 500 nm trong từ trường 0,3 T)
Một vạch Zeeman thường ở $\lambda = \qty{500}{nm}$ được quan sát trong từ trường $\qty{0.3}{T}$. Tìm độ dịch năng lượng, độ dịch bước sóng, và năng suất phân giải $\lambda/\Delta\lambda$ mà máy quang phổ cần để tách các vạch.

Theo @eq:stg-bohr-magneton, $\mu_\mathrm{B}B = \qty{5.788e-5}{eV/T} \times \qty{0.3}{T} = \qty{1.74e-5}{eV}$. Bản thân photon mang $hc/\lambda = \qty{2.48}{eV}$, nên độ dịch chỉ bằng bảy phần triệu. Theo @eq:stg-zeeman-dl,
$$
\Delta\lambda = \frac{(\qty{1.602e-19}{C})(\qty{0.3}{T})(\qty{5.00e-7}{m})^2}{4\pi(\qty{9.109e-31}{kg})(\qty{2.998e8}{m/s})} = \qty{3.50e-12}{m}.
$$
Tức là $\qty{0.0035}{nm}$. Máy quang phổ cần $\lambda/\Delta\lambda = 1{,}43 \times 10^5$. Một cách tử tốt đạt được mức này, lăng kính thì không.
:::

## Zeeman đo e/m

Ngày 2 tháng 9 năm 1896, ở Leiden, Pieter Zeeman đặt một ngọn lửa natri giữa hai cực của một nam châm điện. Khi bật từ trường cỡ $\qty{1}{T}$, hai vạch D màu vàng rộng ra gấp hai đến ba lần [@kox1997]. Theo @eq:stg-zeeman-dl, độ dịch ở $\qty{589}{nm}$ chỉ là $\qty{0.016}{nm}$, quá nhỏ để cách tử của ông tách được các vạch. Cuối tháng Mười, Zeeman công bố sự mở rộng này, và chỉ vài ngày sau Hendrik Lorentz đã giải thích được nó. Trong mô hình của Lorentz, một điện tích liên kết trong nguyên tử chuyển động tròn trong từ trường. Tần số của nó dịch đi $eB/(4\pi m)$, tức @eq:stg-zeeman-df cho một điện tích $e$ có khối lượng $m$. Lorentz tiên đoán ba vạch khi nhìn vuông góc với từ trường và hai vạch phân cực tròn khi nhìn dọc theo nó. Zeeman thấy sự phân cực ấy ngày 23 tháng 11 năm 1896, và năm 1897 một vạch lam của cadmi đã tách thành các vạch riêng [@zeeman1897; @kox1997].

Từ độ rộng của các vạch, Zeeman tìm ra tỉ số giữa điện tích và khối lượng của điện tích chuyển động. Giá trị ông thu được cỡ $10^7$ theo đơn vị thời đó, emu trên gam, tức $\qty{1e11}{C/kg}$ [@kox1997]. Ion hiđrô trong điện phân có $\qty{9.6e7}{C/kg}$, nhỏ hơn cỡ một nghìn lần. Điện tích này mang dấu âm. Vài tháng sau, J. J. Thomson tìm thấy một tỉ số cùng cỡ cho tia âm cực (@sec:cri-new-rays). Giá trị ngày nay là $e/m_\mathrm{e} = \qty{1.759e11}{C/kg}$, vậy chỉ nhờ quan sát các vạch rộng ra, Zeeman đã có kết quả sai không quá hai lần. Zeeman và Lorentz được trao chung giải Nobel Vật lí năm 1902.

## Từ trường trên Mặt Trời

Năm 1908, George Ellery Hale quan sát các vết đen bằng kính thiên văn tháp trên núi Wilson ở California. Những người quan sát trước đó đã thấy một số vạch của vết đen trông như bị nhân đôi hoặc mở rộng. Hale chỉ ra rằng hai phần ấy phân cực tròn theo hai chiều ngược nhau, giống một nguồn trong phòng thí nghiệm nhìn dọc theo từ trường [@hale1908]. Vậy vết đen chứa một từ trường hướng dọc theo đường ngắm. Từ độ tách, ông tìm được từ trường khoảng từ 0,26 đến $\qty{0.29}{T}$, gấp hàng nghìn lần từ trường Trái Đất [@hale1908; @borrero2011]. Đó là từ trường đầu tiên được đo bên ngoài Trái Đất.

::: figure fig:stg-sunspot {fig=q1-10-sunspot width=1}
Phác hoạ những gì Hale thấy. (a) Khe của máy quang phổ cắt ngang một vết đen. (b) Dọc theo khe, vạch hấp thụ là vạch đơn trên bề mặt sáng và tách thành hai vạch ở chỗ khe cắt qua vết đen. Nhìn dọc theo từ trường, vạch giữa của bộ ba biến mất. Độ tách được vẽ lớn hơn thực tế rất nhiều.
:::

Ngày nay các nhà thiên văn vẫn đo từ trường Mặt Trời theo cách này. Họ chọn những vạch mà các mức của chúng có spin, vì các vạch này dịch nhiều hơn vạch Zeeman thường. Độ dịch của một vạch như thế bằng một số $g_\mathrm{eff}$ nhân với độ dịch thường của @eq:stg-zeeman-dl. Vạch sắt ở $\qty{630.25}{nm}$, được nhiều kính thiên văn Mặt Trời sử dụng, có $g_\mathrm{eff} = 2{,}5$ [@borrero2011; @franz2016].

::: example ex:stg-sunspot (Từ trường của một vết đen)
Trong phổ của một vết đen, mỗi phần ngoài của vạch sắt ở $\qty{630.25}{nm}$ cách tâm vạch $\qty{0.010}{nm}$. Tìm từ trường, và từ trường mà một vạch Zeeman thường có cùng độ dịch sẽ cho.

Với thừa số $g_\mathrm{eff}$, @eq:stg-zeeman-dl cho
$$
B = \frac{4\pi m_\mathrm{e}c\,\Delta\lambda}{g_\mathrm{eff}\,e\lambda^2} = \frac{4\pi(\qty{9.109e-31}{kg})(\qty{2.998e8}{m/s})(\qty{1.0e-11}{m})}{2.5\,(\qty{1.602e-19}{C})(\qty{6.3025e-7}{m})^2} = \qty{0.22}{T}.
$$
Một vạch thường với $g_\mathrm{eff} = 1$ và cùng độ dịch sẽ cho $\qty{0.54}{T}$. Nếu nhầm hai loại vạch với nhau, ta sẽ được từ trường lớn gấp 2,5 lần thực tế. Từ trường $\qty{0.22}{T}$ gần với kết quả của Hale, và gấp khoảng bốn nghìn lần từ trường Trái Đất.
:::

## Hiệu ứng dị thường

Phần lớn các vạch không tách thành ba. Năm 1898, người ta đã thấy những vạch tách thành nhiều phần hơn [@kox1997]. Vạch D của natri ở $\qty{589.6}{nm}$ tách thành bốn vạch, còn vạch ở $\qty{589.0}{nm}$ tách thành sáu [@eisberg1985]. Không mô hình nào dựa trên quỹ đạo giải thích được hiệu ứng Zeeman dị thường này cho đến năm 1925. Lời giải thích cần đến spin và thừa số g bằng 2 của nó (@sec:stg-spin). Một mức chứa cả mômen từ quỹ đạo lẫn mômen từ spin có các mức con cách nhau $g\mu_\mathrm{B}B$. Thừa số $g$ ấy là riêng của từng mức và khác nhau giữa các mức. Khi đó các bước nhảy không còn gom thành ba nhóm. Các vạch kép của natri và hiệu ứng Zeeman dị thường của nó chính là điều Uhlenbeck và Goudsmit muốn giải thích năm 1925 [@uhlenbeck1925]. Chùm bạc và các vạch natri cho thấy cùng một spin của electron.

::: check chk:stg-zeeman
1. Một vạch Zeeman thường được quan sát trong từ trường $\qty{2.0}{T}$. Ba vạch của nó cách nhau bao nhiêu theo tần số?
2. Vì sao một vạch Zeeman thường cho ba vạch chứ không phải năm, dù mức trên của nó có năm mức con?
3. Vì sao Hale thấy hai vạch trong vết đen, chứ không phải ba?
:::
