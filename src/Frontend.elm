module Frontend exposing (..)

import Auth.Common
import Browser exposing (UrlRequest(..))
import Browser.Navigation
import Effect.Browser.Navigation
import Effect.Command as Command exposing (Command, FrontendOnly)
import Effect.Lamdera
import Effect.Subscription as Subscription exposing (Subscription)
import Lamdera
import Types exposing (..)
import Url exposing (Url)
import Website


type alias Model =
    FrontendModel


app :
    { init : Url -> Browser.Navigation.Key -> ( Model, Cmd FrontendMsg )
    , view : Model -> Browser.Document FrontendMsg
    , update : FrontendMsg -> Model -> ( Model, Cmd FrontendMsg )
    , updateFromBackend : ToFrontend -> Model -> ( Model, Cmd FrontendMsg )
    , subscriptions : Model -> Sub FrontendMsg
    , onUrlRequest : UrlRequest -> FrontendMsg
    , onUrlChange : Url -> FrontendMsg
    }
app =
    Effect.Lamdera.frontend Lamdera.sendToBackend
        { init = \url key -> ( Tuple.first (init url key), Command.none )
        , onUrlRequest = UrlClicked
        , onUrlChange = UrlChanged
        , update = websiteUpdate
        , updateFromBackend = \_ model -> ( model, Command.none )
        , subscriptions = \_ -> Subscription.none
        , view = Website.view
        }


websiteUpdate : FrontendMsg -> Model -> ( Model, Command FrontendOnly ToBackend FrontendMsg )
websiteUpdate msg model =
    case msg of
        UrlClicked (Internal url) ->
            ( model, Effect.Browser.Navigation.load (Url.toString url) )

        UrlClicked (External url) ->
            ( model, Effect.Browser.Navigation.load url )

        _ ->
            ( model, Command.none )


init : Url -> Effect.Browser.Navigation.Key -> ( FrontendModel, Command FrontendOnly ToBackend FrontendMsg )
init url key =
    ( { key = key
      , currentRoute = Default
      , adminPage = { logs = [] }
      , authFlow = Auth.Common.Idle
      , authRedirectBaseUrl = { url | query = Nothing, fragment = Nothing }
      , login = NotLogged False
      , currentUser = Nothing
      , pendingAuth = False
      , preferences = defaultPreferences
      , emailPasswordForm =
            { email = ""
            , password = ""
            , confirmPassword = ""
            , name = ""
            , isSignupMode = False
            , error = Nothing
            }
      , profileDropdownOpen = False
      , loginModalOpen = False
      , portFeedback = Nothing
      }
    , Command.none
    )
