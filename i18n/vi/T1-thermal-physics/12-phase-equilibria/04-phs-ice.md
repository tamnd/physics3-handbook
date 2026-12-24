---
title: Nước đá dưới áp suất
source: content/T1-thermal-physics/12-phase-equilibria/04-phs-ice.md
source_hash: "8e42e3cb"
translator: agent
reviewed_by: ""
---

Nén phần lớn chất rắn thì chúng nóng chảy ở nhiệt độ cao hơn. Nước đá làm ngược lại, nên đường của nó trên @fig:phs-water-diagram nghiêng sang trái. Mục này tìm độ nghiêng ấy từ @eq:phs-clapeyron và lần theo đường xuống tới \qty{-22}{°C}. Sau đó mục này thử ba câu chuyện dựa vào nó: người trượt băng, sông băng và sợi dây cắt xuyên một khối nước đá.

## Độ dốc của đường nóng chảy

Vì sao nước đá nổi trên chính nước do nó tan ra? Trong nước đá Ih, mỗi phân tử giữ bốn phân tử láng giềng bằng liên kết hiđrô, ở bốn đỉnh của một tứ diện. Mạng lục giác mà chúng dựng nên rất thưa. Trong chất lỏng, các liên kết liên tục đứt rồi lại nối, và các phân tử xếp sát nhau hơn. Ở điểm ba, một kilôgam nước đá chiếm $1/916{,}709 = \qty{1.09086e-3}{m^3}$ [@feistel2006], còn một kilôgam nước chiếm $1/999{,}793 = \qty{1.00021e-3}{m^3}$ [@wagner2002]. Vì thế sự nóng chảy làm thể tích co lại $\Delta v = \qty{-9.0652e-5}{m^3/kg}$, tức 8,3 %.

Ẩn nhiệt nóng chảy ở đó gần bằng \qty{333.43}{kJ/kg} [@feistel2006]. Với các số này, @eq:phs-clapeyron cho độ dốc của đường tại điểm ba:
$$ \frac{\mathrm{d}p}{\mathrm{d}T} = \frac{333430}{273.16 \times (-9.0652 \times 10^{-5})} = \qty{-13.465}{MPa/K} . $$ {#eq:phs-melt-slope}
Lật ngược lại, mỗi megapascal hạ nhiệt độ nóng chảy \qty{0.0743}{K}. Phương trình IAPWS của đường, khớp với các phép đo nước đá đang tan, có độ dốc \qty{-13.466}{MPa/K} tại cùng điểm ấy [@iapws2011].

Các thế hóa học kể cùng câu chuyện mà không cần đại số. Theo @eq:phs-dmu, áp suất tăng thì $\mu$ của mỗi pha tăng $V_\mathrm{m}\,\mathrm{d}p$. Nước đá có thể tích lớn hơn nên $\mu$ của nó tăng nhiều hơn, và ở nhiệt độ nóng chảy cũ, chất lỏng giờ thắng thế. Hạ nhiệt độ thì cả hai thế lại tăng, thế của chất lỏng tăng nhiều hơn vì chất lỏng có entropy lớn hơn. Cứ mỗi megapascal, ở chừng \qty{0.074}{K} dưới điểm cũ, hai thế lại gặp nhau.

## Đường xuống tới nước đá III

@fig:phs-melting vẽ toàn bộ đường của nước đá Ih theo phương trình IAPWS. Gần điểm ba, đường thẳng của @eq:phs-melt-slope bám sát nó, nhưng xuống thấp hơn thì hai đường tách ra. Ở \qty{-5}{°C}, nước đá cần \qty{60.0}{MPa} để tan, và ở \qty{-10}{°C} cần \qty{110.0}{MPa}. Ở \qty{251.165}{K}, tức \qty{-21.985}{°C}, dưới \qty{208.566}{MPa}, đường gặp nước đá III. Đó là nhiệt độ thấp nhất mà nước lỏng còn bền, ở bất kì áp suất nào.

::: figure fig:phs-melting {fig=t1-12-melting width=1}
Đường nóng chảy của nước đá Ih theo phương trình IAPWS [@iapws2011], với nhiệt độ trên trục ngang và áp suất trên trục đứng. (a) Toàn bộ đường, từ điểm ba tới điểm mà nước đá Ih, nước đá III và chất lỏng gặp nhau, ở \qty{-21.985}{°C} và \qty{208.566}{MPa}. Đường nét đứt có độ dốc của @eq:phs-melt-slope. (b) Phần \qty{15}{MPa} đầu tiên, với áp suất dưới lưỡi giày trượt, ở đáy một sông băng dày \qty{1}{km} và ở \qty{-1}{°C}.
:::

Đường cong đi vì cả hai vế của @eq:phs-clapeyron đều thay đổi dọc theo nó. Khi hai pha lạnh đi, ẩn nhiệt giảm, vì chất lỏng có nhiệt dung lớn hơn. Chất lỏng cũng bị nén nhiều hơn nước đá, nên khoảng chênh $\Delta v$ tăng. Cả hai điều làm độ dốc thoải dần: \qty{-12.75}{MPa/K} ở \qty{-1}{°C}, và \qty{-7.37}{MPa/K} nơi nước đá III bắt đầu. Nước đá III và các nước đá áp suất cao khác đặc hơn chất lỏng, nên đường của chúng nghiêng sang phải, như trên @fig:phs-water-diagram.

::: example ex:phs-melt-pressure (Nén nước đá ở -1 °C)
Một khối nước đá ở \qty{-1}{°C} bị nén trong một xilanh thép chắc. Từ @eq:phs-melt-slope, hãy ước lượng áp suất mà ở đó nó bắt đầu tan, và so sánh với đường IAPWS.

*Giải.* Từ điểm ba ở \qty{273.16}{K} xuống \qty{272.15}{K}, nhiệt độ giảm \qty{1.01}{K}. Với độ dốc của @eq:phs-melt-slope, áp suất phải tăng
$$ \Delta p = 13.465 \times 1.01 = \qty{13.60}{MPa} . $$
Ở độ chính xác này, \qty{612}{Pa} của điểm ba chẳng thêm gì. Vậy nước đá bắt đầu tan gần \qty{13.6}{MPa}, tức 134 atmôtphe. Trên mỗi xentimét vuông, đó là trọng lượng của \qty{139}{kg}.

*Kiểm tra.* Đường IAPWS cho \qty{13.23}{MPa} [@iapws2011]. Đường thẳng cao hơn 2,8 %, vì ở \qty{-1}{°C} độ dốc đã giảm còn \qty{-12.75}{MPa/K}. Với các giá trị tròn hơn, B1 tìm được $\mathrm{d}T/\mathrm{d}p = \qty{-7.41e-8}{K/Pa}$, cũng cho \qty{13.6}{MPa}.
:::

## Người trượt băng

Lưỡi giày trượt có làm tan lớp nước đá bên dưới không? Câu chuyện này vẫn được kể, và các số của @fig:phs-melting thử được nó. Một người trượt băng nặng \qty{70}{kg} đứng trên một lưỡi rộng \qty{3}{mm}. Lưỡi cong theo chiều dài, nên chỉ chừng \qty{3}{cm} của nó chạm vào nước đá. Khi đó áp suất là $70 \times 9{,}81/(0{,}003 \times 0{,}03) = \qty{7.6}{MPa}$, và nó hạ nhiệt độ nóng chảy \qty{0.57}{K}.

Sân băng được giữ gần \qty{-5}{°C}, nơi nước đá cần \qty{60}{MPa} để tan, gấp tám lần. Một cú rẽ gắt trên \qty{1}{cm} lưỡi cho \qty{23}{MPa}, chỉ đủ làm tan nước đá tới \qty{-1.8}{°C}. Dưới \qty{-22}{°C}, không áp suất nào làm tan được nước đá Ih, vì đường của nó dừng ở đó. Thế mà nước đá vẫn trơn trong mùa đông giá. Hai nguyên nhân khác gánh phần chính [@rosenberg2005]. Ma sát dưới lưỡi đang chạy làm ấm nước đá và làm tan một màng mỏng. Ngoài ra, bề mặt nước đá có một lớp mỏng cư xử như chất lỏng, ở nhiệt độ thấp hơn \qty{0}{°C} nhiều.

## Sông băng

Áp suất có vai trò thật ở đáy sông băng, nơi lớp băng dày và khoảng cách tới điểm nóng chảy nhỏ. Dưới \qty{1000}{m} băng, áp suất là $917 \times 9{,}81 \times 1000 = \qty{9.00}{MPa}$, hạ nhiệt độ nóng chảy \qty{0.67}{K}. Các nhà băng hà học dùng \qty{0.098}{K/MPa} thay cho \qty{0.0743}{K/MPa}, vì nước trong sông băng có hoà tan không khí. Điều đó cho \qty{-0.88}{°C} ở đáy [@cuffey2010].

Trong sông băng ôn đới, băng ở đúng nhiệt độ nóng chảy khắp mọi chỗ, nên có một màng nước nằm ở đáy. Khi ấy sông băng vừa chảy vừa trượt trên đá. Khi gặp một mỏm nhỏ, băng ở phía thượng nguồn ép mạnh hơn và tan. Nước chảy vòng qua mỏm và đông lại ở phía hạ nguồn, nơi áp suất thấp hơn. Nhiệt toả ra khi đông đặc truyền ngược qua mỏm, làm tan thêm băng ở phía thượng nguồn. Sự tan rồi đông lại này gọi là sự tái đông. Nó đưa băng vòng qua những mỏm nhỏ, nơi nhiệt chỉ phải đi một quãng ngắn. Quanh những mỏm lớn, băng chảy dẻo mà vượt qua.

## Sợi dây xuyên qua khối nước đá

Cũng nhờ sự tái đông mà một sợi dây đi xuyên qua một khối nước đá, để lại khối nguyên vẹn (@fig:phs-wire). Một sợi dây thép dày \qty{0.5}{mm} vắt qua một khối rộng \qty{5}{cm}, mỗi đầu treo \qty{5}{kg}. Lực kéo \qty{98.1}{N} của nó đè lên $0{,}5 \times 50 = \qty{25}{mm^2}$, tức áp suất \qty{3.9}{MPa}. Dưới dây, nước đá tan ở \qty{0.29}{K} thấp hơn nhiệt độ nóng chảy thường.

::: figure fig:phs-wire {fig=t1-12-wire width=1}
Sợi dây xuyên qua khối nước đá. (a) Một sợi dây mảnh vắt qua một khối nước đá ở \qty{0}{°C} đặt trên hai giá, mỗi đầu treo một quả nặng. Sau vài giờ, dây đã đi xuyên qua mà khối vẫn nguyên. (b) Mặt cắt ngang qua dây. Nước đá dưới dây tan, nước chảy vòng qua dây và đông lại phía trên. Ẩn nhiệt của sự đông đặc truyền xuống qua dây tới phần nước đá đang tan.
:::

Nước bị ép ra từ dưới dây chảy vòng lên phía trên. Ở đó nó trở về áp suất không khí và đông lại. Sự đông đặc phía trên toả ra đúng phần ẩn nhiệt mà sự tan phía dưới thu vào. Nhiệt ấy phải đi qua dây, nên dây đồng cắt nhanh hơn dây nilông cùng cỡ. Khối nước đá cũng phải ở đúng nhiệt độ nóng chảy. Nước đá lấy từ tủ đông ở \qty{-18}{°C} không bị cắt, vì \qty{3.9}{MPa} chỉ hạ nhiệt độ nóng chảy của nó \qty{0.29}{K}. Sợi dây phải chờ tới khi khối nước đá ấm lên.

::: check chk:phs-ice
1. Vì sao đường giữa nước đá Ih và nước nghiêng sang trái, còn đường của đá khô nghiêng sang phải?
2. Theo đường thẳng của @eq:phs-melt-slope, nhiệt độ nóng chảy giảm bao nhiêu dưới \qty{50}{MPa}? Độ giảm thật lớn hơn hay nhỏ hơn?
3. Vì sao áp suất không giải thích được việc nước đá trơn ở \qty{-10}{°C}?
4. Một sợi dây được vắt qua một khối nước đá vừa lấy thẳng từ tủ đông. Vì sao nó không cắt khối ngay?
:::
