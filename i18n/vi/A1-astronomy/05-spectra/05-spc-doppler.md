---
title: Dịch chuyển Doppler
source: content/A1-astronomy/05-spectra/05-spc-doppler.md
source_hash: "df13aa1b"
translator: agent:m1ch12
reviewed_by: ""
---

Trong phòng thí nghiệm, vạch H$\alpha$ của hiđrô nằm ở $\qty{656.28}{nm}$ trong không khí, dù đèn nào phát ra nó. Mỗi vạch của một nguyên tố đều có bước sóng cố định như thế. Trong quang phổ của một ngôi sao cũng hiện ra mẫu vạch ấy, nhưng vạch nào cũng lệch đi một chút về một phía. Mẫu vạch vẫn cho biết đó là nguyên tố nào (@sec:spc-lines). Còn độ dịch cho biết một điều mới: ngôi sao chuyển động ra sao. Mục này đo chuyển động đó bằng hiệu ứng Doppler của Tập M2 (@sec:wsp-light-doppler).

## Độ dịch của một vạch

Muốn hiểu chuyển động làm dịch vạch thế nào, ta hãy theo dõi các đỉnh sóng của ánh sáng. Ngôi sao phát ánh sáng với chu kì $T_0$, nên trong hệ quy chiếu gắn với nó, các đỉnh sóng cách nhau $\lambda_0 = cT_0$. Đó là bước sóng khi đứng yên, cũng là bước sóng mà phòng thí nghiệm đo được. Bây giờ cho ngôi sao đi ra xa ta với tốc độ $v_\mathrm{r}$, @fig:spc-doppler-crests.

::: figure fig:spc-doppler-crests {fig=a1-05-doppler-crests width=0.8}
Các đỉnh sóng của ánh sáng từ một ngôi sao đang đi ra xa người quan sát, một hình phác không theo tỉ lệ. Ngôi sao được vẽ ở bốn chỗ cách nhau một chu kì $T_0$, và mỗi nửa đường tròn là đỉnh sóng mà nó phát ra từ một trong các chỗ đó. Ngôi sao đi được $v_\mathrm{r} T_0$ giữa hai đỉnh sóng, nên về phía người quan sát các đỉnh sóng cách nhau $\lambda = (c + v_\mathrm{r})T_0$. Tốc độ được vẽ là $v_\mathrm{r} = 0{,}25c$, nhanh hơn một ngôi sao thật hàng nghìn lần, để thấy rõ các khoảng cách.
:::

::: derivation der:spc-radial-velocity (Độ dịch của một vạch do chuyển động của nguồn)
Ngôi sao phát ra một đỉnh sóng, và một chu kì $T_0$ sau thì phát ra đỉnh tiếp theo. Trong thời gian đó đỉnh thứ nhất đi được $cT_0$ về phía ta, còn ngôi sao đi ra xa ta một đoạn $v_\mathrm{r}T_0$. Hai đỉnh sóng đến chỗ ta cách nhau $(c + v_\mathrm{r})T_0$, nên bước sóng ta đo được là
$$ \lambda = (c + v_\mathrm{r})\,T_0 = \lambda_0 + v_\mathrm{r} T_0 . $$
Độ dịch là $\Delta\lambda = \lambda - \lambda_0 = v_\mathrm{r}T_0 = v_\mathrm{r}\lambda_0/c$. Cũng có kết quả đó từ công thức của M2 cho ánh sáng ở tốc độ thấp, $f' = f(1 - v_\mathrm{r}/c)$ (@sec:wsp-light-doppler): khi đó $\lambda = c/f' \approx \lambda_0 (1 + v_\mathrm{r}/c)$.
:::

Tốc độ của nguồn dọc theo đường ngắm là **vận tốc xuyên tâm** $v_\mathrm{r}$. Như trong @sec:dst-motions, vận tốc này dương khi nguồn đi ra xa ta và âm khi nguồn lại gần. Rút tốc độ này ra từ phép suy ra ở trên, ta được
$$ v_\mathrm{r} = c\,\frac{\Delta\lambda}{\lambda_0} , \qquad \Delta\lambda = \lambda - \lambda_0 . $$ {#eq:spc-radial-velocity}
Vậy nguồn đi ra xa có $\Delta\lambda > 0$, và các vạch của nó dịch về phía đỏ. Còn nguồn lại gần thì có các vạch dịch về phía lam, @fig:spc-doppler-lines.

Ta tin được @eq:spc-radial-velocity đến đâu? Công thức đúng khi $v_\mathrm{r} \ll c$, vì nó là số hạng đầu của công thức chính xác của thuyết tương đối, mà Tập R1 suy ra. Số hạng tiếp theo có bậc $(v_\mathrm{r}/c)^2$. Ở $\qty{3000}{km/s}$, tức một phần trăm tốc độ ánh sáng, công thức sai chưa đến nửa phần trăm. Các ngôi sao của Ngân Hà chuyển động chậm hơn nhiều. Chuyển động vuông góc với đường ngắm không gây ra độ dịch nào ở bậc này. Cần để ý thêm một điều: lấy $\lambda$ và $\lambda_0$ cùng trong không khí hoặc cùng trong chân không. Khi đó tỉ số $\Delta\lambda/\lambda_0$ như nhau trong cả hai trường hợp.

::: figure fig:spc-doppler-lines {fig=a1-05-doppler-lines width=1}
Vạch H$\alpha$ gần $\qty{656.28}{nm}$ trong ba quang phổ, vẽ thành dải. Trên: một ngôi sao lại gần với tốc độ $\qty{100}{km/s}$. Giữa: vạch khi đứng yên, với một đường đứt nét qua chỗ của nó. Dưới: một ngôi sao đi ra xa với tốc độ $\qty{100}{km/s}$. Theo @eq:spc-radial-velocity mỗi độ dịch là $\qty{0.219}{nm}$. Độ rộng của vạch và các màu chỉ để cho thấy vạch ở đâu; chúng không phải là mô hình của một ngôi sao.
:::

::: example ex:spc-star-halpha (Tốc độ của một ngôi sao từ vạch H$\alpha$ của nó)
Trong quang phổ của một ngôi sao, vạch H$\alpha$ của hiđrô ở $\lambda = \qty{656.50}{nm}$ trong không khí. Trong phòng thí nghiệm nó ở $\lambda_0 = \qty{656.28}{nm}$ trong không khí. Tìm vận tốc xuyên tâm của ngôi sao.

Độ dịch là $\Delta\lambda = \qty{656.50}{nm} - \qty{656.28}{nm} = \qty{0.22}{nm}$. Theo @eq:spc-radial-velocity
$$ v_\mathrm{r} = c\,\frac{\Delta\lambda}{\lambda_0} = \const[4]{c} \times \frac{\qty{0.22}{nm}}{\qty{656.28}{nm}} = \qty{1.0e2}{km/s} . $$
Độ dịch về phía đỏ, nên ngôi sao đi ra xa ta với tốc độ khoảng $\qty{100}{km/s}$. Độ dịch biết đến hai chữ số, và tốc độ cũng vậy. Tốc độ nhỏ hơn $c$ rất nhiều, nên công thức dùng được.
:::

Đọc theo chiều ngược lại, công thức ấy cho độ dịch từ tốc độ. Sao Barnard có $v_\mathrm{r} = \qty{-110.47}{km/s}$ trong Gaia DR3 [@vallenari2023], nên vạch H$\alpha$ của nó dịch đi $\qty{-0.2418}{nm}$, đến $\qty{656.04}{nm}$. Độ dịch nhỏ, nhưng máy chụp phổ tốt đo được nó chính xác đến một phần nhỏ của chính nó. Các nhà thiên văn cũng không chỉ dựa vào một vạch. Họ đo nhiều vạch cùng lúc, và trung bình các độ dịch chính xác hơn độ dịch của bất kì vạch riêng lẻ nào.

## Dịch chuyển đỏ

Mọi vạch của một nguồn chuyển động đều dịch, nhưng vạch đỏ dịch nhiều nanômét hơn vạch lam. Một con số duy nhất dùng được cho tất cả. Hãy chia độ dịch của một vạch cho bước sóng khi đứng yên của nó. Tỉ số đó là **dịch chuyển đỏ** $z$ của nguồn:
$$ z = \frac{\Delta\lambda}{\lambda_0} = \frac{\lambda - \lambda_0}{\lambda_0} . $$ {#eq:spc-redshift}
Khi $v_\mathrm{r} \ll c$, @eq:spc-radial-velocity cho $z = v_\mathrm{r}/c$. Vậy $z$ phụ thuộc vào chuyển động chứ không phụ thuộc vào vạch: mọi vạch của nguồn có cùng $z$. Do đó độ dịch tính bằng nanômét tăng theo bước sóng, @fig:spc-redshift-comb. Nguồn lại gần có $z < 0$, gọi là dịch chuyển xanh.

::: figure fig:spc-redshift-comb {fig=a1-05-redshift-comb width=1 interactive=spc-doppler}
Bốn vạch Balmer của hiđrô khi đứng yên (trên) và với dịch chuyển đỏ $z = 0{,}02$ (dưới), với bước sóng của chúng trong không khí [@kramida2026]. Mỗi vạch dịch đi $z\lambda_0$: H$\delta$ dịch $\qty{8.2}{nm}$ còn H$\alpha$ dịch $\qty{13.1}{nm}$. Vạch càng đỏ thì độ dịch tính bằng nanômét càng lớn, nhưng $z$ như nhau cho cả bốn vạch.
:::

Giá trị $z$ chung còn là một phép thử. Một mẫu vạch bị dịch đi cả khối thì vẫn giữ nguyên tỉ số giữa các bước sóng. Vậy nếu bốn vạch của @fig:spc-redshift-comb đều cho $z = 0{,}02$, chúng là các vạch Balmer của cùng một nguồn đang chuyển động. Nếu chúng cho bốn giá trị $z$ khác nhau, mẫu vạch đó thuộc về nguyên tố khác, hoặc không thuộc về một nguồn duy nhất nào. Vật gì có thể chuyển động nhanh như vậy? Dịch chuyển đỏ 0,02 nghĩa là $v_\mathrm{r} = \qty{6.0e3}{km/s}$, lớn hơn nhiều so với bất kì ngôi sao nào của Ngân Hà. Những tốc độ như vậy là của các thiên hà khác. Chương 11 dùng dịch chuyển đỏ của chúng để tìm xem các thiên hà chuyển động ra sao. Chương 12 cho thấy vì sao dịch chuyển đỏ lớn cần nhiều hơn công thức của mục này.

## Các độ dịch lớn đến đâu

Máy chụp phổ phải thấy được độ dịch nhỏ đến đâu? @fig:spc-shift-scale đặt các tốc độ của chương này và của Chương 6 trên cùng một thang. Ở vạch H$\alpha$, độ dịch đi từ vài phần nghìn nanômét với mép Mặt Trời đến hơn mười nanômét với một thiên hà. Muốn thấy tốc độ $v_\mathrm{r}$, máy chụp phổ phải tách được hai bước sóng chênh nhau $\lambda v_\mathrm{r}/c$. Với $\qty{2}{km/s}$, chênh lệch đó là một phần 150 000. Vì vậy năng suất phân giải $\lambda/\Delta\lambda$ của @sec:spc-prism-grating phải lớn hơn 150 000.

::: figure fig:spc-shift-scale {fig=a1-05-shift-scale width=1}
Độ lớn của một số tốc độ dọc theo đường ngắm, trên thang lôgarit (dưới), và độ dịch của vạch H$\alpha$ mà mỗi tốc độ gây ra theo @eq:spc-radial-velocity (trên). Từ trái sang phải: mép Mặt Trời (@ex:spc-sun-edge), Trái Đất trên quỹ đạo (@ex:sky-orbit-speed), cụm Hyades và sao Barnard từ Gaia DR3 [@vallenari2023] (@sec:dst-motions), và một thiên hà có $z = 0{,}02$. Ở đây chỉ độ lớn của mỗi tốc độ là đáng kể. Quá một phần mười tốc độ ánh sáng (vùng tô) thì công thức bậc nhất không còn đúng.
:::

Nhưng kính thiên văn cũng chuyển động, và chuyển động đó cộng thêm vào độ dịch. Trái Đất đi quanh Mặt Trời với tốc độ $\qty{29.8}{km/s}$ (@ex:sky-orbit-speed) và quay quanh trục với tốc độ đến $\qty{0.47}{km/s}$ ở xích đạo. Một ngôi sao nằm trong mặt phẳng quỹ đạo Trái Đất có vẻ đổi vận tốc xuyên tâm đến $\qty{29.8}{km/s}$ theo mỗi chiều trong một năm (@exr:spc-earth-orbit). Các nhà thiên văn loại bỏ các chuyển động này, nên vận tốc xuyên tâm trong danh mục là tốc độ so với Mặt Trời. Bước sóng trong atlas của @fig:spc-opening cũng được chuyển sang hệ quy chiếu của Mặt Trời theo cách đó [@kurucz2005].

## Sự quay của Mặt Trời

Dịch chuyển Doppler còn đo được Mặt Trời quay nhanh hay chậm. Khi Mặt Trời quay, hai mép của nó chuyển động dọc theo đường ngắm theo hai chiều ngược nhau. Nhìn từ Trái Đất với hướng bắc ở trên, mép đông (bên trái) tiến về phía ta, còn mép tây (bên phải) đi ra xa, @fig:spc-sun-rotation. Vì vậy một vạch từ mép đông dịch về phía lam, còn cùng vạch đó từ mép tây dịch về phía đỏ.

Đừng bao giờ nhìn vào Mặt Trời, bằng mắt thường hay qua bất kì dụng cụ nào, và đừng bao giờ hướng kính quang phổ, điện thoại hay ống nhòm vào nó. Các phép đo của mục này lấy từ những kính thiên văn Mặt Trời được làm riêng cho việc đó.

::: figure fig:spc-sun-rotation {fig=a1-05-sun-rotation width=1}
Sự quay của Mặt Trời trong quang phổ của nó. Trái: đĩa Mặt Trời với hướng bắc ở trên và hướng đông ở bên trái, như trên bầu trời, một hình phác không theo tỉ lệ. Mép đông tiến về phía ta và mép tây đi ra xa. Phải: một mô hình của lõi vạch H$\alpha$ từ hai mép. Đường cong là của ánh sáng toàn bộ Mặt Trời từ atlas Kitt Peak [@kurucz2005], dịch đi $\qty{-0.0044}{nm}$ với mép đông và $\qty{+0.0044}{nm}$ với mép tây. Đường đứt nét đánh dấu lõi của đường cong khi đứng yên.
:::

::: example ex:spc-sun-edge (Tốc độ của mép Mặt Trời)
Ở mép đông của Mặt Trời, vạch H$\alpha$ dịch đi $\qty{-0.0044}{nm}$, và ở mép tây dịch đi $\qty{+0.0044}{nm}$. Tìm tốc độ của mép, và thời gian Mặt Trời quay hết một vòng.

Nửa hiệu của hai độ dịch là $\qty{0.0044}{nm}$. Mọi độ dịch mà hai mép có chung, chẳng hạn từ chuyển động của Trái Đất, bị loại khỏi hiệu đó. Theo @eq:spc-radial-velocity
$$ v = c\,\frac{\Delta\lambda}{\lambda_0} = \const[4]{c} \times \frac{\qty{0.0044}{nm}}{\qty{656.28}{nm}} = \qty{2.0}{km/s} . $$
Mép đi hết một vòng tròn bán kính $R_\odot = \const{R_sun}$ trong thời gian
$$ P = \frac{2\pi R_\odot}{v} = \frac{2\pi \times \const{R_sun}}{\qty{2.0}{km/s}} = \qty{2.2e6}{s} = \qty{25}{d} . $$
Bảng của Fraknoi và các đồng tác giả cho 24 ngày 16 giờ ở xích đạo, từ các vết đen và từ dịch chuyển Doppler ở mép Mặt Trời [@fraknoi2022, Table 15.1]. Cả hai làm tròn thành 25 ngày.
:::

Các vết đen Mặt Trời cũng cho thấy sự quay khi chúng đi qua đĩa. Vậy dùng dịch chuyển Doppler để làm gì? Phương pháp này không cần vết đen nào, và dùng được cho cả các ngôi sao khác. Một ngôi sao ở xa không cho ta thấy mép của nó, nhưng sự quay làm mỗi vạch rộng ra. Một phía của ngôi sao dịch vạch về phía lam, phía kia dịch về phía đỏ. Vì thế độ rộng của vạch cho biết tốc độ của mép ngôi sao dọc theo đường ngắm.

::: check chk:spc-doppler
1. Một vạch khi đứng yên ở $\qty{500.00}{nm}$ xuất hiện ở $\qty{499.88}{nm}$. Nguồn lại gần hay đi ra xa? Tìm vận tốc xuyên tâm của nó.
2. Vì sao công thức $v_\mathrm{r} = c\,\Delta\lambda/\lambda_0$ không đúng với một thiên hà có $z = 0{,}5$?
3. Một nguồn có $z = 0{,}01$. Các vạch H$\beta$ ở $\qty{486.14}{nm}$ và H$\alpha$ ở $\qty{656.28}{nm}$ của nó dịch đi bao nhiêu nanômét?
4. Một ngôi sao chuyển động vuông góc với đường ngắm với tốc độ $\qty{50}{km/s}$ và không có chuyển động dọc theo nó. Các vạch của nó dịch đi bao xa, ở bậc nhất?
5. Vì sao hiệu các độ dịch ở hai mép Mặt Trời không phụ thuộc vào chuyển động của Trái Đất dọc theo đường đến Mặt Trời?
:::
