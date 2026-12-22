---
title: Bài tập
source: content/E3-optics/03-lenses-mirrors/exercises.md
source_hash: "ed8d07b9"
translator: agent
reviewed_by: ""
---

## Một mặt cầu

::: exercise exr:lns-fish-bowl {level=1 kind=computation}
Một bể cá tròn bán kính \qty{15}{cm} chứa đầy nước có $n = 1{,}333$, và thành thủy tinh mỏng. Một con cá ở cách thành gần \qty{5.0}{cm}, trên đường thẳng từ tâm tới mắt bạn (@fig:lns-exr-bowl). Ánh sáng đi từ con cá tới mắt, nên lấy nước ở bên trái và không khí ở bên phải. (a) Tìm dấu của $R$, và vị trí ảnh của con cá. (b) Với một mặt cầu, số phóng đại là $m = -n_1 s_\mathrm{i}/(n_2 s_\mathrm{o})$. Con cá trông lớn hơn bao nhiêu? (c) Làm lại với con cá ở tâm bể.

::: figure fig:lns-exr-bowl {fig=e3-03-exr-bowl width=0.6}
Bể nước tròn bán kính \qty{15}{cm} với tâm $C$. Con cá $O$ ở trong thành gần \qty{5.0}{cm}, trên đường thẳng từ $C$ tới mắt. Ảnh $I$ của nó nằm gần thành hơn một chút.
:::
:::

::: exercise exr:lns-glass-rod {level=2 kind=computation}
Một thanh thủy tinh dài có $n = 1{,}50$, đầu thanh tròn với bán kính \qty{2.0}{cm} và lồi ra về phía vật. Một vật nhỏ ở trước đầu thanh \qty{8.0}{cm}, trên trục. (a) Tìm ảnh trong thanh khi thanh ở trong không khí. Ảnh có phải ảnh thật không? (b) Tìm ảnh khi thanh và vật ở dưới nước có $n = 1{,}333$. (c) Tìm số phóng đại trong cả hai trường hợp với $m = -n_1 s_\mathrm{i}/(n_2 s_\mathrm{o})$.
:::

::: exercise exr:lns-bead {level=2 kind=context}
Một số kính hiển vi thời kì đầu chỉ có một thấu kính, là một hạt thủy tinh nhỏ. (a) Dùng công thức $nD/\big(4(n - 1)\big)$ cho khoảng cách từ tâm tới tiêu điểm của quả cầu. Tìm tiêu điểm của hạt có $D = \qty{1.0}{mm}$ và $n = 1{,}52$, đo từ mặt sau của hạt. (b) Làm như vậy với giọt nước rộng \qty{4.0}{mm}. (c) Trong kính hiển vi như vậy, vật phải đặt sát hạt thủy tinh. Hãy giải thích vì sao, bằng cách đảo chiều các tia.
:::

::: exercise exr:lns-ball-formula {level=3 kind=derivation}
(a) Làm theo các bước của @ex:lns-ball bằng kí hiệu, với quả cầu đường kính $D$ và chiết suất $n$. Chứng minh rằng tiêu điểm cận trục cách tâm quả cầu một khoảng
$$ \frac{nD}{4(n - 1)} $$
(b) Tìm khoảng cách $s_\mathrm{i}$ từ mặt sau tới tiêu điểm. Chứng minh rằng $s_\mathrm{i} < 0$ nếu $n > 2$, và giải thích các tia khi đó đi thế nào.
:::

## Thấu kính mỏng

::: exercise exr:lns-lens-flip {level=1 kind=computation}
Một thấu kính có $n = 1{,}50$, $R_1 = +\qty{40}{mm}$ và $R_2 = -\qty{60}{mm}$. (a) Tìm tiêu cự và độ tụ. (b) Lật ngược thấu kính, để mặt bán kính \qty{60}{mm} gặp ánh sáng trước. Tìm $R_1$ và $R_2$ mới, và chứng minh rằng tiêu cự không đổi.
:::

::: exercise exr:lns-reading-glasses {level=1 kind=context}
Kính đọc sách có độ tụ $+2{,}5\ \mathrm{D}$. (a) Tìm tiêu cự. (b) Người đọc cầm sách cách kính \qty{0.25}{m}. Ảnh của trang sách ở đâu, và là ảnh thật hay ảo? (c) Mắt người này không nhìn rõ được vật gần hơn khoảng \qty{0.6}{m}. Hãy giải thích kính giúp như thế nào.
:::

::: exercise exr:lns-water-lens {level=2 kind=computation}
Trong môi trường chiết suất $n_\mathrm{m}$, công thức người làm thấu kính có $n/n_\mathrm{m}$ ở chỗ của $n$. (a) Một thấu kính thủy tinh có $n = 1{,}52$ có $f = \qty{100}{mm}$ trong không khí. Tìm tiêu cự của nó dưới nước, với $n_\mathrm{m} = 1{,}333$. (b) Hãy giải thích vì sao mở mắt dưới nước thì thấy nhòe, và vì sao kính lặn mặt phẳng giúp nhìn rõ.
:::

::: exercise exr:lns-newton {level=2 kind=derivation}
Đo khoảng cách vật từ $F$ và khoảng cách ảnh từ $F'$: $x_\mathrm{o} = s_\mathrm{o} - f$ và $x_\mathrm{i} = s_\mathrm{i} - f$. (a) Chứng minh rằng công thức thấu kính mỏng trở thành $x_\mathrm{o}x_\mathrm{i} = f^2$. Đó là dạng Newton. (b) Chứng minh rằng $m = -f/x_\mathrm{o} = -x_\mathrm{i}/f$. (c) Thấu kính có $f = \qty{50}{mm}$ tạo ảnh của một vật ở cách \qty{1.0}{m}. Ảnh ở xa hơn $F'$ bao nhiêu?
:::

## Ảnh

::: exercise exr:lns-phone-close {level=2 kind=computation}
Thấu kính điện thoại của @ex:lns-phone, có $f = \qty{4.25}{mm}$, chụp cận cảnh một đồng xu rộng \qty{23}{mm} ở \qty{10}{cm}. (a) Tìm khoảng cách ảnh. Thấu kính phải dịch bao nhiêu so với vị trí của nó khi chụp vật ở xa? (b) Tìm số phóng đại và độ lớn ảnh của đồng xu. (c) So sánh độ dịch này với độ dịch khi chụp một người ở \qty{3.0}{m}.
:::

::: exercise exr:lns-projector-design {level=2 kind=context}
Một máy chiếu nhỏ có tấm tạo ảnh rộng \qty{24}{mm}. Nó phải tạo hình rộng \qty{2.0}{m} trên màn cách thấu kính \qty{5.0}{m}. (a) Tìm số phóng đại. (b) Tìm khoảng cách từ tấm tạo ảnh tới thấu kính và tiêu cự của thấu kính. (c) Máy chiếu dời lại gần màn hơn. Tấm tạo ảnh phải dịch lại gần thấu kính hay ra xa thấu kính?
:::

::: exercise exr:lns-bessel {level=3 kind=derivation}
Một vật và một màn đứng cách nhau khoảng cố định $L$, và một thấu kính hội tụ di chuyển giữa chúng (@fig:lns-exr-bessel). (a) Chứng minh rằng thấu kính chỉ tạo ảnh rõ nét trên màn nếu $L \ge 4f$. (b) Với $L > 4f$, có hai vị trí của thấu kính, cách nhau khoảng $d$. Chứng minh rằng $f = (L^2 - d^2)/(4L)$. (c) Tìm hai vị trí với $L = \qty{500}{mm}$ và $f = \qty{100}{mm}$. Tìm $m$ tại mỗi vị trí, và tích của hai giá trị $m$.

::: figure fig:lns-exr-bessel {fig=e3-03-exr-bessel width=0.85}
Vật $O$ và màn cách nhau khoảng cố định $L$. Thấu kính cho ảnh rõ nét trên màn tại hai vị trí, cách nhau khoảng $d$. Ở vị trí thứ nhất ảnh lớn, ở vị trí thứ hai ảnh nhỏ. Hai khoảng cách vật lần lượt là khoảng cách ảnh của nhau.
:::
:::

## Gương cầu

::: exercise exr:lns-spoon {level=1 kind=context}
Lòng của cái thìa canh là một phần mặt cầu bán kính \qty{3.0}{cm}. Bạn nhìn vào thìa từ khoảng cách \qty{30}{cm} (@fig:lns-exr-spoon). (a) Tìm ảnh khuôn mặt bạn ở mặt trong của lòng thìa. Ảnh có cùng chiều không? (b) Tìm ảnh ở mặt lưng của thìa. (c) So sánh độ lớn của hai ảnh.

::: figure fig:lns-exr-spoon {fig=e3-03-exr-spoon width=0.85}
Khuôn mặt cách cái thìa \qty{30}{cm}, không theo tỉ lệ. (a) Mặt trong của lòng thìa là gương cầu lõm và cho ảnh thật nhỏ, lộn ngược, ở trước thìa. (b) Mặt lưng của thìa là gương cầu lồi và cho ảnh ảo nhỏ, cùng chiều, ở sau thìa.
:::
:::

::: exercise exr:lns-mirror-surface {level=2 kind=derivation}
Gương tác dụng như mặt phân cách giữa hai vật liệu có $n_2 = -n_1$, vì tia phản xạ đi ngược lại. Trong @eq:lns-surface, ảnh ở bên phải mặt cầu có $s_\mathrm{i} > 0$. Với gương, ảnh thật nằm trước gương, ở bên trái, nên dùng $-s_\mathrm{i}$ ở chỗ của $s_\mathrm{i}$. (a) Thay $n_2 = -n_1$ và $-s_\mathrm{i}$ vào @eq:lns-surface. Chứng minh rằng bạn được @eq:lns-mirror với $f = -R/2$. (b) Gương phẳng có $R \to \infty$. Chứng minh rằng kết quả cho ảnh ở Chương 2.
:::

::: exercise exr:lns-dentist {level=2 kind=computation}
Nha sĩ cầm một gương cầu lõm nhỏ cách răng \qty{1.5}{cm} và muốn có ảnh cùng chiều, lớn gấp đôi. (a) Tìm khoảng cách ảnh. (b) Tìm tiêu cự và bán kính của gương. (c) Gương dời tới cách răng \qty{2.5}{cm}. Nha sĩ thấy gì?
:::

## Ma trận tia

::: exercise exr:lns-gap-lens {level=1 kind=computation}
Tia song song với trục ở $h = \qty{4.0}{mm}$ gặp thấu kính mỏng có $f = \qty{80}{mm}$, rồi đi qua khoảng trống \qty{50}{mm}. (a) Viết ma trận của thấu kính và khoảng trống gộp lại, theo đúng thứ tự. (b) Tìm độ cao và góc của tia ở cuối khoảng trống. (c) Tia còn đi thêm bao xa thì gặp trục?
:::

::: exercise exr:lns-order {level=1 kind=derivation}
(a) Nhân $\mathsf{T}(d)\,\mathsf{L}(f)$ và $\mathsf{L}(f)\,\mathsf{T}(d)$ với $f = \qty{100}{mm}$ và $d = \qty{50}{mm}$, và chứng tỏ hai tích khác nhau. (b) Mô tả bằng lời đường đi của ánh sáng mà mỗi tích biểu diễn.
:::

::: exercise exr:lns-telephoto {level=2 kind=computation}
Ống kính tele gồm thấu kính hội tụ có $f_1 = \qty{50}{mm}$ và, cách sau nó \qty{30}{mm}, thấu kính phân kì có $f_2 = -\qty{25}{mm}$ (@fig:lns-exr-telephoto). (a) Tìm tiêu cự hiệu dụng. (b) Tìm chỗ ánh sáng song song hội tụ sau thấu kính thứ hai. (c) Tìm mặt phẳng chính thứ hai $H'$. (d) Từ mặt trước ống kính tới tiêu điểm dài bao nhiêu, so với tiêu cự?

::: figure fig:lns-exr-telephoto {fig=e3-03-exr-telephoto width=0.85}
Cặp thấu kính tele: thấu kính hội tụ $L_1$ có $f_1 = \qty{50}{mm}$ và thấu kính phân kì $L_2$ có $f_2 = -\qty{25}{mm}$, cách nhau \qty{30}{mm}. Tia song song với trục bị bẻ về phía trục ở $L_1$, bị bẻ ra xa trục ở $L_2$, và gặp trục tại $F'$.
:::
:::

::: exercise exr:lns-det-one {level=2 kind=derivation}
(a) Chứng tỏ ma trận $\mathsf{S}$ của @eq:lns-surface-matrix có định thức $n_1/n_2$. (b) Thấu kính dày trong không khí gồm mặt vào thủy tinh, lớp thủy tinh và mặt ra không khí. Chứng tỏ ma trận của nó có định thức 1. (c) Với ma trận từ vật tới ảnh, $M_{12} = 0$. Chứng tỏ khi đó $M_{22} = 1/M_{11}$, và cho biết $M_{22}$ tác động thế nào lên góc của tia.
:::

::: exercise exr:lns-ball-matrix {level=3 kind=derivation}
Quả cầu thủy tinh bán kính $R$, chiết suất $n$, đặt trong không khí. (a) Viết ma trận của nó từ đỉnh trước tới đỉnh sau. Ma trận này là tích của một mặt, một khoảng $2R$ và mặt thứ hai. (b) Chứng tỏ tiêu cự hiệu dụng là $nR/\big(2(n - 1)\big)$, như trong @ex:lns-ball. (c) Chứng tỏ cả hai mặt phẳng chính đi qua tâm quả cầu.
:::

## Quang sai

::: exercise exr:lns-lsa-scale {level=1 kind=computation}
Tia ở $h = \qty{1.0}{mm}$ qua quả cầu của @ex:lns-ball-aberration cắt trục ở trước tiêu điểm cận trục \qty{0.080}{mm}. (a) Dùng luật $h^2$ để dự đoán độ lệch của các tia ở \qty{2.0}{mm} và \qty{4.0}{mm}. (b) Lần tia chính xác cho \qty{0.324}{mm} và \qty{1.415}{mm}. Tìm sai số phần trăm của luật $h^2$ ở mỗi độ cao.
:::

::: exercise exr:lns-water-drop {level=2 kind=context}
Giọt nước trên lá gần như một quả cầu, đường kính \qty{4.0}{mm}, với $n = 1{,}333$ (@fig:lns-exr-drop). (a) Tìm tiêu điểm cận trục của giọt nước, tính từ tâm. (b) Dùng @eq:lns-ball-exact để tìm chỗ tia nắng ở $h = \qty{1.5}{mm}$ cắt trục. (c) Người làm vườn nói giọt nước làm cháy lá dưới nắng. Dùng các kết quả trên để xét xem tiêu điểm của giọt nước có nằm trên lá không.

::: figure fig:lns-exr-drop {fig=e3-03-exr-drop width=0.6}
Giọt nước đường kính \qty{4.0}{mm}, vẽ như một quả cầu tâm $C$, ánh nắng chiếu từ bên trái. Các tia cận trục hội tụ tại $F$, còn tia ở $h = \qty{1.5}{mm}$ cắt trục gần giọt nước hơn.
:::
:::

::: exercise exr:lns-achromat-design {level=2 kind=computation}
Thiết kế thấu kính tiêu sắc dán có $f = \qty{200}{mm}$ từ N-BK7, với $n_\mathrm{d} = 1{,}5168$ và $V_\mathrm{d} = 64{,}17$, và N-F2, với $n_\mathrm{d} = 1{,}62005$ và $V_\mathrm{d} = 36{,}43$ (@fig:lns-exr-achromat). (a) Tìm độ tụ $P_1$ và $P_2$ của hai thấu kính. (b) Thấu kính crown có hai mặt cùng bán kính. Tìm bán kính đó. (c) Thấu kính flint khớp với mặt sau của thấu kính crown. Tìm bán kính mặt thứ hai của nó.

::: figure fig:lns-exr-achromat {fig=e3-03-exr-achromat width=0.6}
Thấu kính tiêu sắc dán. Thấu kính crown hai mặt lồi, cùng bán kính $R$ ở cả hai mặt, dán với thấu kính bằng thủy tinh flint. Mặt dán có bán kính $-R$, và mặt cuối có bán kính $R_2$.
:::
:::

::: exercise exr:lns-stop-down {level=2 kind=context}
Ống kính máy ảnh có $f = \qty{50}{mm}$ và khẩu độ đường kính \qty{25}{mm}. Người chụp khép lỗ chắn tới khẩu độ \qty{12.5}{mm}. (a) Vết mờ do quang sai cầu giảm đi bao nhiêu lần? (b) Ánh sáng tới cảm biến giảm đi bao nhiêu lần, và thời gian phơi sáng phải thay đổi thế nào? (c) Sắc sai của ống kính có thay đổi không? Giải thích bằng @eq:lns-chromatic.
:::

## Thực hành

::: exercise exr:lns-lab-intercepts {level=2 kind=data}
Dùng đường thẳng khớp của bài thực hành ở @sec:lns-torch-lab, với hệ số góc $-0{,}989$ và tung độ gốc $9{,}78\ \mathrm{m}^{-1}$. (a) Tìm chỗ đường thẳng cắt trục hoành, và tiêu cự suy ra từ điểm đó. (b) Giải thích vì sao hai giao điểm với hai trục cho hai giá trị khác nhau, và bài thực hành báo cáo $f$ nào. (c) Mũi tên cao \qty{10}{mm}. Tìm chiều cao của ảnh ở $s_\mathrm{o} = \qty{150}{mm}$ và ở $s_\mathrm{o} = \qty{700}{mm}$.
:::

::: exercise exr:lns-exif {level=1 kind=context}
Dữ liệu EXIF của một ảnh ghi tiêu cự \qty{5.1}{mm}, tương đương 35 mm là \qty{23}{mm} và số f 1,8. (a) Tìm đường chéo cảm biến. (b) Số f là tiêu cự chia cho đường kính khẩu độ. Tìm đường kính khẩu độ.
:::
