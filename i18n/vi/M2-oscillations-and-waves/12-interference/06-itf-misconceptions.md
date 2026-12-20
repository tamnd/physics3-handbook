---
title: Quan niệm sai
source: content/M2-oscillations-and-waves/12-interference/06-itf-misconceptions.md
source_hash: "64b7fc9b"
translator: agent:m1ch13
reviewed_by: ""
---

Mỗi khối dưới đây nêu một [quan niệm sai]{.idx key="quan niệm sai!về giao thoa"} thường gặp, giải thích vì sao nó có vẻ đúng, và đưa ra kiến thức vật lí thay thế nó.

::: misconception mis:itf-energy-destroyed (Tại một chỗ âm nhỏ, năng lượng bị phá huỷ)
*Quan niệm.* Hai sóng gặp nhau tại một chỗ âm nhỏ và triệt tiêu nhau. Năng lượng của hai sóng tại chỗ đó mất đi, nên giao thoa phá huỷ năng lượng.

*Vì sao nó có vẻ đúng.* Tại chỗ âm nhỏ, không khí không chuyển động, và không khí không chuyển động thì không có năng lượng âm. [Tai nghe chống ồn]{.idx key="tai nghe chống ồn"} cũng có vẻ xoá bỏ âm thanh.

*Vật lí.* Giao thoa chuyển năng lượng từ chỗ này sang chỗ khác, chứ không phá huỷ nó. Trên một đường âm to, cường độ là $4I_1$, gấp đôi tổng của hai nguồn, như @sec:itf-energy cho thấy. Trung bình của $4I_1\cos^2(\phi/2)$ trên một chu kì đầy đủ của $\phi$ là $2I_1$, nên trên một vùng có nhiều đường âm to và âm nhỏ, cường độ của hai nguồn cộng lại. @fig:itf-far-intensity cho thấy các đỉnh âm to nhận năng lượng của các hướng âm nhỏ. Khi hai nguồn gần nhau hơn khoảng một bước sóng, tổng theo mọi hướng có thể khác $2I_1$. Khi đó mỗi nguồn đẩy ngược lại áp suất của nguồn kia, và công suất mà các nguồn phát ra thay đổi, như @exr:itf-energy-sphere cho thấy. Năng lượng vẫn được bảo toàn, vì khi đó bộ khuếch đại cấp ra công suất nhiều hơn hoặc ít hơn. Tai nghe chống ồn chỉ tạo ra một chỗ âm nhỏ trong khoảng không gian nhỏ ở tai bạn, và không xoá âm thanh khỏi căn phòng.
:::

::: misconception mis:itf-twice-loud (Hai cái loa luôn cho âm to gấp đôi một cái)
*Quan niệm.* Một cái loa cho một cường độ nào đó tại chỗ ngồi của bạn. Thêm một cái loa thứ hai phát cùng âm thanh, thì cường độ tại chỗ ngồi của bạn lớn gấp đôi.

*Vì sao nó có vẻ đúng.* Hai cái đèn trên bàn đúng là cho ánh sáng gấp đôi một cái. Với nhạc và tiếng nói từ hai cái loa, ở phần lớn chỗ ngồi, cái loa thứ hai cũng thêm vào một cường độ gần bằng như thế.

*Vật lí.* Điều đó chỉ đúng cho các nguồn không kết hợp, theo @eq:itf-incoherent. Hai cái loa phát một âm đều từ một bộ khuếch đại là kết hợp, và cường độ tuân theo @eq:itf-two-general. Trên một đường âm to, nó gấp bốn lần cường độ của một cái loa, và trên một đường âm nhỏ, nó gần bằng không, như @lab:itf-two-speakers cho thấy. Cường độ gấp đôi là trung bình trên nhiều đường âm to và âm nhỏ, chứ không phải giá trị tại chỗ ngồi của bạn. Nhạc có nhiều tần số, và mỗi tần số có các đường âm to và âm nhỏ riêng. Ở phần lớn chỗ ngồi, có tần số to và có tần số nhỏ, nên tổng gần bằng hai lần của một cái loa. Hai cái đèn là không kết hợp, nên cường độ của chúng cộng lại tại mọi điểm (@sec:itf-random-phases).
:::

::: misconception mis:itf-sharp-edges (Nhiễu xạ chỉ xảy ra ở các mép sắc)
*Quan niệm.* Nhiễu xạ là sự uốn của sóng quanh một mép sắc, như mép của một lưỡi dao cạo hoặc của một khe hẹp. Một vật trơn hoặc tròn không gây nhiễu xạ.

*Vì sao nó có vẻ đúng.* Các hình ảnh nhiễu xạ quen thuộc nhất đến từ các khe hẹp và các mép sắc. Bóng của một đồng xu dưới ánh sáng của một bóng đèn nhỏ có mép trông sắc nét.

*Vật lí.* Nhiễu xạ xảy ra mỗi khi một mặt sóng có bề rộng giới hạn, theo nguyên lí Huygens (@sec:itf-huygens). Mỗi điểm của phần mở của mặt sóng là một nguồn sóng con. Độ loe của sóng phụ thuộc vào bề rộng $a$ của phần mở, chứ không phụ thuộc vào hình dạng mép của nó. Điểm không đầu tiên ở $\sin\theta = \lambda/a$, theo @eq:itf-gap-zero. Vì thế một chùm không có mép nào cũng loe ra. Âm của một cái loa có kích thước hữu hạn loe ra theo cách này, và chùm tia laser cũng vậy. Mọi mép, sắc hay tròn, đều cho một mép bóng rộng khoảng $\sqrt{\lambda L}$ ở khoảng cách $L$ phía sau nó (@sec:itf-edges). Với ánh sáng ở $\qty{2}{m}$, bề rộng này khoảng một milimét, nên mép bóng của đồng xu trông sắc nét đối với mắt.
:::

::: misconception mis:itf-small-gap-blocks (Một khe hẹp hơn bước sóng chặn sóng lại)
*Quan niệm.* Sóng cần chỗ để đi qua. Nếu một khe hẹp hơn một bước sóng, sóng không lọt qua được và bị chặn lại.

*Vì sao nó có vẻ đúng.* Một khe hẹp đúng là cho ít công suất đi qua hơn một khe rộng. Sóng đi ra phía sau nó cũng loe ra mọi hướng, nên nó yếu theo mỗi hướng.

*Vật lí.* Một khe hẹp hơn $\lambda$ không chặn sóng. Khe đóng vai trò như một nguồn nhỏ duy nhất: sóng phía sau nó loe ra thành các nửa vòng tròn theo mọi hướng, và @eq:itf-gap-intensity không có điểm không nào. Cánh cửa của @ex:itf-door trong @sec:itf-door-harbour rộng $\qty{0.90}{m}$, và âm $\qty{200}{Hz}$, với $\lambda = \qty{1.715}{m}$, đi qua nó và lấp đầy cả căn phòng phía sau. Vì thế bạn nghe được các nốt trầm của bản nhạc qua một cánh cửa chỉ hé mở. Một khe hẹp cho ít công suất đi qua hơn, vì khe nhận ít phần hơn của mặt sóng tới. Nhưng sóng đi qua loe vào vùng bóng, nơi một khe rộng gần như không để lại sóng nào.
:::

::: misconception mis:itf-any-steady (Hai nguồn bất kì đều cho một hình ảnh giao thoa ổn định)
*Quan niệm.* Hai nguồn sóng luôn tạo ra các đường âm to và âm nhỏ đứng yên. Hai cây vĩ cầm, hai cái đèn hay hai điện thoại phát một âm đều phải cho một hình ảnh cố định.

*Vì sao nó có vẻ đúng.* Gợn sóng của hai hòn đá trên mặt ao và hai cái loa của @sec:itf-two-sources đúng là cho một hình ảnh cố định. Quy tắc cho các chỗ âm to và âm nhỏ chỉ dùng hiệu đường đi.

*Vật lí.* Quy tắc của @eq:itf-loud-quiet chỉ đúng cho các nguồn có cùng tần số và hiệu pha cố định, tức là các nguồn kết hợp (@sec:itf-steady). Nếu hai tần số khác nhau $\qty{1}{Hz}$, hình ảnh dịch qua mỗi điểm một lần mỗi giây, như hai cây vĩ cầm của @ex:itf-violins cho thấy. Hai điện thoại phát cùng một tệp âm thanh có thể khác nhau khoảng $\qty{0.1}{Hz}$ ở $\qty{2}{kHz}$, vì đồng hồ của chúng khác nhau (@exr:itf-phone-clocks). Nếu hiệu pha nhảy ngẫu nhiên, các cường độ cộng lại, và hình ảnh trung bình phẳng (@fig:itf-incoherent). Hai cái đèn thuộc loại này. Cách thường dùng để có một hình ảnh ổn định là tách một nguồn làm hai, như bài thực hành làm với một điện thoại và hai cái loa trên cùng một dây.
:::
