module Website exposing (view)

{-| Temporary packaging probe. Not the public brochure. -}
import Browser
import Html

view : model -> Browser.Document msg
view _ =
    { title = "Synthesis Frame"
    , body =
        [ Html.main_ []
            [ Html.h1 [] [ Html.text "Synthesis Frame" ]
            , Html.p [] [ Html.text "Pre-VDR readiness. Packaging probe." ]
            ]
        ]
    }
